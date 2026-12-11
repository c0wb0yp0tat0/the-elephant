#!/usr/bin/env python3
"""Render the ops-state ledger as a linked, human-readable HTML site.

Engine-side tool (lives on main); content lives on ops-state. Everything is
written under --out (default `_site`) ONLY — the source tree is never touched
and the Pages upload artifact is the whitelisted `_site` directory.

Markdown -> <name>.html. JSON / shell / text -> a preformatted <name>.html.
Every link inside a rendered page is rewritten to another rendered page —
never to raw markdown. Subdirectories get an index.html so folder links land
on a rendered listing too. The ledger root's index.html is the hand-written
hub (copied verbatim). No external assets, no network, no server.
"""
from __future__ import annotations

import argparse
import html
from pathlib import Path
import posixpath
import re
import shutil
import sys
import urllib.parse
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parent
SKIP_DIRS = {".git", "__pycache__", ".pytest_cache", ".github",
             "enforcement-evidence", "portable-instrument-kit", "hermes-memory-chain",
             "_ops_state", "_site"}
# Operational state files never render: upstream comment previews and etag/seen
# bookkeeping are not site content.
SKIP_FILES = {"bot/state.json", "bot/batch-state.json"}
TEXT_EXTS = {".json", ".sh", ".txt"}
HUB = "index.html"  # the one hand-written page passed through verbatim


def skipped(rel: Path) -> bool:
    """Judge only ledger-relative parts: an absolute path containing '_ops_state' (the CI ledger root) must not skip everything."""
    return any(part in SKIP_DIRS for part in rel.parts)

CSS = """
:root { color-scheme: light dark; --bg:#0b0d10; --card:#12161b; --fg:#e8edf2; --muted:#9aa7b4; --line:#232a32; --accent:#4a84fe; }
@media (prefers-color-scheme: light) {
  :root { --bg:#f5f7fa; --card:#fff; --fg:#17202a; --muted:#5b6875; --line:#dfe5ec; --accent:#1861c9; }
}
* { box-sizing: border-box; }
body { margin:0; background:var(--bg); color:var(--fg); font:16px/1.62 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif; }
nav { position:sticky; top:0; background:color-mix(in srgb,var(--bg) 90%,transparent); backdrop-filter:blur(6px); border-bottom:1px solid var(--line); padding:10px 18px; display:flex; gap:14px; flex-wrap:wrap; font-size:.9rem; }
nav a { color:var(--muted); text-decoration:none; }
nav a:hover { color:var(--accent); }
main { max-width:860px; margin:0 auto; padding:30px 20px 80px; }
article { background:var(--card); border:1px solid var(--line); border-radius:14px; padding:26px 28px; }
h1,h2,h3 { line-height:1.3; }
h1 { font-size:1.6rem; border-bottom:1px solid var(--line); padding-bottom:.4em; }
h2 { font-size:1.2rem; margin-top:1.6em; }
a { color:var(--accent); text-decoration:none; }
a:hover { text-decoration:underline; }
table { display:block; max-width:100%; overflow-x:auto; border-collapse:collapse; margin:1em 0; font-size:.92em; }
th,td { padding:8px 12px; border-bottom:1px solid var(--line); text-align:left; vertical-align:top; }
th { color:var(--muted); font-size:.8em; text-transform:uppercase; letter-spacing:.05em; }
code { background:color-mix(in srgb,var(--card) 75%,var(--line)); padding:1px 5px; border-radius:5px; font-size:.88em; }
pre { background:color-mix(in srgb,var(--card) 75%,var(--line)); border:1px solid var(--line); border-radius:10px; padding:14px 16px; overflow-x:auto; }
pre code { background:none; padding:0; }
blockquote { border-left:3px solid var(--line); margin:1em 0; padding:2px 16px; color:var(--muted); }
img { max-width:100%; }
.dirlist { list-style:none; padding:0; }
.dirlist li { padding:8px 0; border-bottom:1px solid var(--line); }
.dirlist .kind { color:var(--muted); font-size:.85em; margin-left:8px; }
"""


def nav_for(rel: Path) -> str:
    prefix = posixpath.relpath(".", rel.parent.as_posix()) if rel.parent.as_posix() != "." else "."
    def link(target, label):
        return f'<a href="{posixpath.join(prefix, target)}">{label}</a>'
    return "<nav>" + "".join([
        link("index.html", "Home"),
        link("NAVIGATION.html", "Map"),
        link("ANSWER.html", "Answer"),
        link("PLAN.html", "Plan"),
        link("run-record.html", "Run record"),
        link("kernel/receipts.json.html", "Receipts"),
    ]) + "</nav>"


def page(title: str, body: str, rel: Path) -> str:
    return ("<!doctype html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">"
            f"<title>{html.escape(title)}</title><style>{CSS}</style></head><body>"
            f"{nav_for(rel)}<main><article>{body}</article></main></body></html>\n")


def title_for(text: str, fallback: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def rewrite_links(body: str) -> str:
    """Point every relative link at a rendered page, never raw markdown."""
    def fix(match):
        url = match.group(1)
        if url.startswith(("http://", "https://", "#", "mailto:", "data:")):
            return match.group(0)
        base, sep, frag = url.partition("#")
        if base.endswith("/"):
            base = base + "index.html"
        elif base.endswith(".md"):
            base = base[:-3] + ".html"
        elif base.endswith(".json"):
            base = base + ".html"
        elif base.endswith(".sh"):
            base = base + ".html"
        elif base.endswith(".txt"):
            base = base + ".html"
        return f'href="{base}{sep}{frag}"'
    return re.sub(r'href="([^"]+)"', fix, body)


def safe_fragment(body: str) -> str:
    """Allowlist sanitizer (approach adopted from xngg1021's fix/audit-p0-p3): upstream titles, labels and states reach rendered pages."""
    import bleach  # lazy and fail-closed: a missing bleach raises, it never falls back to raw HTML

    # No <img>: a remote image in an upstream title would be a tracking beacon.
    tags = set(bleach.sanitizer.ALLOWED_TAGS) | {
        "p", "pre", "code", "div", "span", "h1", "h2", "h3", "h4", "h5", "h6",
        "table", "thead", "tbody", "th", "td", "tr", "hr", "br", "del",
    }
    return bleach.clean(body, tags=tags, attributes={"a": ["href", "title"]},
                        protocols={"https", "http", "mailto"}, strip=True)


def render_markdown(path: Path, rel: Path, out: Path) -> None:
    text = path.read_text(encoding="utf-8")
    # No whole-doc pre-escape: sources are repo-trusted, and pre-escaping
    # double-escapes fenced code and breaks '>' blockquotes. Untrusted
    # upstream fields are escaped at the source (backlog_watch.render_markdown).
    import markdown  # lazy: the skip/text paths stay importable where markdown is not installed

    body = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])
    body = safe_fragment(rewrite_links(body))
    target = out / rel.with_suffix(".html")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(page(title_for(text, path.stem), body, rel), encoding="utf-8")


def render_text(path: Path, rel: Path, out: Path) -> None:
    text = path.read_text(encoding="utf-8", errors="replace")
    body = f"<h1>{html.escape(path.name)}</h1><pre><code>{html.escape(text)}</code></pre>"
    target = out / Path(rel.as_posix() + ".html")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(page(path.name, body, rel), encoding="utf-8")


def copy_static_html(path: Path, rel: Path, out: Path) -> None:
    """Pre-rendered twins and the hand-written hub pass through verbatim."""
    target = out / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(path.read_bytes())


def render_dir_indexes(ledger: Path, out: Path) -> int:
    count = 0
    dirs = sorted({p for p in ledger.rglob("*") if p.is_dir() and not skipped(p.relative_to(ledger))})
    for directory in dirs:
        if directory == ledger:
            continue
        rel_dir = directory.relative_to(ledger)
        target_dir = out / rel_dir
        items = []
        # List what was actually rendered: markdown and text sources only exist as .html in the output.
        for child in sorted(target_dir.iterdir()) if target_dir.is_dir() else []:
            if child.name == "index.html" or child.name.startswith("."):
                continue
            if child.is_dir():
                if any(child.rglob("*.html")):
                    items.append(f'<li><a href="{url_quote(child.name)}/index.html">{html.escape(child.name)}/</a><span class="kind">folder</span></li>')
            elif child.suffix.lower() == ".html":
                items.append(f'<li><a href="{url_quote(child.name)}">{html.escape(child.stem)}</a><span class="kind">page</span></li>')
        body = f"<h1>{html.escape(rel_dir.as_posix())}/</h1><ul class=\"dirlist\">" + "".join(items) + "</ul>"
        if (target_dir / "index.html").is_file():  # an authored index.md is the landing page: keep it (a colliding directory fails the write instead)
            continue
        target_dir.mkdir(parents=True, exist_ok=True)
        (target_dir / "index.html").write_text(page(rel_dir.as_posix(), body, rel_dir / "index.html"), encoding="utf-8")
        count += 1
    return count


def url_quote(name: str) -> str:
    return html.escape(urllib.parse.quote(name), quote=True)


class _DeadLinkFilter(HTMLParser):
    """Re-emits a page verbatim, turning anchors whose target was not published into plain spans."""

    def __init__(self, page_dir: str, out: Path):
        super().__init__(convert_charrefs=False)
        self.page_dir, self.out, self.parts, self.dead_depth = page_dir, out, [], 0
        self.live_open = False

    def _is_dead(self, href: str) -> bool:
        href = href.strip()
        if not href or href.startswith(("#", "/")) or re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", href):
            return False  # fragments, absolute paths and any scheme are not this site's files
        target = urllib.parse.unquote(href.split("#", 1)[0].split("?", 1)[0])
        if not target:
            return False
        resolved = posixpath.normpath(posixpath.join(self.page_dir, target))
        if resolved == ".." or resolved.startswith("../"):
            return True
        candidate = self.out / resolved
        if target.endswith("/") or candidate.is_dir():
            return not (candidate / "index.html").is_file()  # Pages serves a directory's index for a slash-less link too
        return not candidate.is_file()

    def handle_starttag(self, tag, attrs):
        if tag == "a":  # a new <a> implicitly closes the open one, as a browser parses it
            if self.dead_depth:
                self.dead_depth = 0
                self.parts.append("</span>")
            elif self.live_open:
                self.parts.append("</a>")
            self.live_open = False
            href = dict(attrs).get("href")
            if href is not None and self._is_dead(href):
                self.dead_depth = 1
                self.parts.append('<span class="dead-link" title="not published on this site">')
                return
            self.live_open = True
        self.parts.append(self.get_starttag_text())

    def handle_endtag(self, tag):
        if tag == "a" and self.dead_depth:
            self.dead_depth = 0
            self.parts.append("</span>")
        else:
            if tag == "a":
                self.live_open = False
            self.parts.append(f"</{tag}>")

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)  # HTML5 ignores the slash: <a href="x" /> opens a link

    def handle_data(self, data):
        self.parts.append(data)

    def handle_entityref(self, name):
        self.parts.append(f"&{name};")

    def handle_charref(self, name):
        self.parts.append(f"&#{name};")

    def handle_comment(self, data):
        self.parts.append(f"<!--{data}-->")

    def parse_html_declaration(self, i):
        # Marked sections (<![CDATA[ ... ]]>, <![endif]>) reach different handlers per Python version and lose their
        # closer on the way; keep the exact source slice instead of whatever the handlers emitted.
        mark = len(self.parts)
        j = super().parse_html_declaration(i)
        if j >= 0 and self.rawdata[i:i + 3] == "<![":
            del self.parts[mark:]
            self.parts.append(self.rawdata[i:j])
        return j

    def handle_decl(self, decl):
        self.parts.append(f"<!{decl}>")

    def handle_pi(self, data):
        self.parts.append(f"<?{data}>")


def neutralize_dead_links(out: Path) -> int:
    """Post-pass over the published tree: a relative link to a file that was not rendered would 404."""
    changed = 0
    for page_path in sorted(out.rglob("*")):
        if not page_path.is_file() or page_path.suffix.lower() != ".html":
            continue
        text = page_path.read_text(encoding="utf-8", errors="replace")
        rel_dir = page_path.parent.relative_to(out).as_posix()
        filt = _DeadLinkFilter(rel_dir, out)
        filt.feed(text)
        filt.close()
        new = "".join(filt.parts)
        if new != text:
            page_path.write_text(new, encoding="utf-8")
            changed += 1
    return changed


def main() -> int:
    ap = argparse.ArgumentParser(description="Render the ops-state ledger into _site (sources untouched).")
    ap.add_argument("--ledger", type=Path, default=None, help="content root (default: repo root)")
    ap.add_argument("--out", type=Path, default=None, help="output root (default: <repo>/_site)")
    args = ap.parse_args()
    ledger = (args.ledger or ROOT).resolve()
    out = (args.out or (ROOT / "_site")).resolve()
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True, exist_ok=True)
    count = 0
    files = [p for p in sorted(ledger.rglob("*")) if p.is_file() and not skipped(p.relative_to(ledger)) and p.relative_to(ledger).as_posix() not in SKIP_FILES]
    hub_copied = False
    for path in sorted(files, key=lambda p: p.relative_to(ledger).as_posix() == HUB):  # the hand-written hub is written last, so an index.md can never replace it
        rel = path.relative_to(ledger)
        if path.suffix == ".md":
            render_markdown(path, rel, out)
            count += 1
        elif path.suffix in TEXT_EXTS:
            render_text(path, rel, out)
            count += 1
        elif path.suffix.lower() == ".html" and rel.as_posix() == HUB:
            # Standalone html is otherwise never published: a twin of a live source is re-rendered, and an
            # orphan (any case, any suffix chain) is a stale or unreviewed page. Directory indexes are generated.
            copy_static_html(path, rel, out)
            hub_copied = True
            count += 1
    count += render_dir_indexes(ledger, out)
    neutralize_dead_links(out)
    print(f"rendered {count} documents into {out} (ledger: {ledger})")
    if not hub_copied:  # only the hand-written hub proves the URL root exists; generated indexes and index.md never do
        print(f"error: nothing publishable (hand-written root {HUB} missing; {count} documents rendered); refusing to deploy a 404", file=sys.stderr)
        return 3
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
