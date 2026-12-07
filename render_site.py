#!/usr/bin/env python3
"""Render every document in the-elephant as a linked, human-readable HTML twin.

Markdown -> <name>.html next to the source. JSON / shell / text -> a
preformatted <name>.html. Every link inside a rendered page is rewritten to
another rendered page — never to raw markdown. Subdirectories get an
index.html so folder links land on a rendered listing too. The root
index.html is the hand-written hub. No external assets, no network, no server.
"""
from pathlib import Path
import html
import posixpath
import re
import markdown

ROOT = Path(__file__).resolve().parent
SKIP_DIRS = {".git", "__pycache__", ".pytest_cache", ".github",
          "enforcement-evidence", "portable-instrument-kit", "hermes-memory-chain"}
# Operational state files never render: upstream comment previews and etag/seen
# bookkeeping are not site content.
SKIP_FILES = {"bot/state.json", "bot/batch-state.json"}
TEXT_EXTS = {".json", ".sh", ".txt"}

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


def render_markdown(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    # No whole-doc pre-escape: sources are repo-trusted, and pre-escaping
    # double-escapes fenced code and breaks '>' blockquotes. Untrusted
    # upstream fields are escaped at the source (backlog_watch.render_markdown).
    body = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])
    body = rewrite_links(body)
    rel = path.relative_to(ROOT)
    path.with_suffix(".html").write_text(page(title_for(text, path.stem), body, rel), encoding="utf-8")


def render_text(path: Path) -> None:
    text = path.read_text(encoding="utf-8", errors="replace")
    body = f"<h1>{html.escape(path.name)}</h1><pre><code>{html.escape(text)}</code></pre>"
    rel = path.relative_to(ROOT)
    path.with_suffix(path.suffix + ".html").write_text(page(path.name, body, rel), encoding="utf-8")


def render_dir_indexes() -> int:
    count = 0
    dirs = sorted({p for p in ROOT.rglob("*") if p.is_dir() and not any(part in SKIP_DIRS for part in p.parts)})
    for directory in dirs:
        if directory == ROOT:
            continue
        rel_dir = directory.relative_to(ROOT)
        items = []
        for child in sorted(directory.iterdir()):
            if child.name == "index.html" or child.name.startswith("."):
                continue
            if child.is_dir():
                if any(child.rglob("*.html")):
                    items.append(f'<li><a href="{child.name}/index.html">{child.name}/</a><span class="kind">folder</span></li>')
            elif child.suffix == ".html":
                label = child.stem
                items.append(f'<li><a href="{child.name}">{label}</a><span class="kind">page</span></li>')
            elif child.suffix == ".png":
                items.append(f'<li><a href="{child.name}">{child.name}</a><span class="kind">image</span></li>')
        body = f"<h1>{html.escape(rel_dir.as_posix())}/</h1><ul class=\"dirlist\">" + "".join(items) + "</ul>"
        rel = rel_dir / "index.html"
        (directory / "index.html").write_text(page(rel_dir.as_posix(), body, rel), encoding="utf-8")
        count += 1
    return count


def main() -> None:
    count = 0
    for path in sorted(ROOT.rglob("*")):
        rel = path.relative_to(ROOT).as_posix()
        if any(part in SKIP_DIRS for part in path.parts) or rel in SKIP_FILES or not path.is_file():
            continue
        if path.suffix == ".md":
            render_markdown(path)
            count += 1
        elif path.suffix in TEXT_EXTS:
            render_text(path)
            count += 1
    count += render_dir_indexes()
    print(f"rendered {count} documents (including directory indexes)")


if __name__ == "__main__":
    main()