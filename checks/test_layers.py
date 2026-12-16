"""Executable edges use consumer rows and provider columns. CI fixtures are clients."""
import ast
from graphlib import CycleError, TopologicalSorter
from pathlib import Path
import re
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
GUARD = 'conversions/54572-fuzzy-guard/'
LEVELS = {
    1: ['proto/fams/*.py', GUARD + 'guard_matching.py'],
    2: ['kernel/ark.py', 'kernel/exports.py', 'kernel/merge_receipt.py', 'kernel/transition.py',
        'kernel/run.sh', 'checks/pins.py', 'checks/main_rules.py'],
    3: [GUARD + p + '.py' for p in ('__init__', 'hermes_adapter', 'fuzzy_guard_core')]
       + [GUARD + 'plugin.yaml', 'bot/bundles.py'],
    4: ['bot/' + p + '.py' for p in ('backlog_watch', 'batch_prep', 'decisions', 'operations',
                                     'publication_state', 'gate_post', 'record_digest', 'watch_reconciliation', 'watch_poll', 'watch_timing')]
       + ['checks/delivery.py', '.github/workflows/backlog-watch.yml'],
    5: ['render_site.py', '.github/workflows/site.yml', 'kernel/historical.sh'],
}
TOOLS = {'bot/conftest.py', 'checks/probes.py', 'checks/full_suite.py', 'checks/ark_light.py',
         'proto/bench_index.py', '.github/workflows/tests.yml', '.github/workflows/pin-check.yml',
         '.github/workflows/edition.yml', '.github/workflows/replay.yml'}


def layers():
    files = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT).decode().split('\0')[:-1]
    result = {}
    for path in map(Path, files):
        name = path.as_posix()
        if path.suffix not in ('.py', '.sh', '.yml', '.yaml'):
            continue
        if name in TOOLS or name.startswith('checks/cases/') or path.match('test_*.py'):
            continue
        matches = [n for n, patterns in LEVELS.items() if any(path.match(p) for p in patterns)]
        assert len(matches) == 1, (name, matches)
        result[name] = matches[0]
    return result


def python_target(argv):
    """Return the module or script operand, not options or script arguments."""
    if not isinstance(argv, (ast.List, ast.Tuple)) or not argv.elts:
        return
    exe, *args = argv.elts
    if ast.unparse(exe) != 'sys.executable':
        if not isinstance(exe, ast.Constant) or not isinstance(exe.value, str):
            return
        if not re.fullmatch(r'python(?:\d+(?:\.\d+)?)?(?:\.exe)?', Path(exe.value).name, re.I):
            return
    args = iter(args)
    for arg in args:
        flag = arg.value if isinstance(arg, ast.Constant) else None
        if flag == '-m':
            module = next(args, None)
            assert isinstance(module, ast.Constant) and isinstance(module.value, str), 'unresolved module'
            yield module.value
            return
        if flag in ('-c', '-'):
            return
        if flag in ('-W', '-X', '--check-hash-based-pycs'):
            next(args, None)
        elif flag == '--':
            yield from script_names(next(args, None))
            return
        elif not isinstance(flag, str) or not flag.startswith('-'):
            yield from script_names(arg)
            return


def script_names(expr):
    if expr is not None:
        for node in ast.walk(expr):
            if isinstance(node, ast.Constant) and isinstance(node.value, str) and node.value.endswith('.py'):
                yield Path(node.value).stem


def command_values(expr, tree, parents):
    """Check literal argument vectors, including assignments in the calling scope."""
    if not isinstance(expr, ast.Name):
        yield expr
        return

    def scope(node):
        while node in parents and not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            node = parents[node]
        return node

    owner = scope(expr)
    for stmt in ast.walk(tree):
        if isinstance(stmt, (ast.Assign, ast.AnnAssign)) and scope(stmt) in (tree, owner):
            bound = stmt.targets if isinstance(stmt, ast.Assign) else [stmt.target]
            if any(isinstance(t, ast.Name) and t.id == expr.id for t in bound):
                yield stmt.value


def targets(name, source, levels):
    modules = {Path(p).stem: p for p in levels if p.endswith('.py') and not p.endswith('/__init__.py')}
    if name == GUARD + 'plugin.yaml':
        yield GUARD + '__init__.py'
    if not name.endswith('.py'):
        for module, path in modules.items():
            if path in source or path[:-3].replace('/', '.') in source.split():
                yield path
        if 'from pins import' in source:
            yield 'checks/pins.py'
        return
    tree = ast.parse(source)
    parents = {child: parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)}
    aliases = {a.asname or a.name: f'{n.module}.{a.name}' for n in ast.walk(tree)
               if isinstance(n, ast.ImportFrom) and n.module in ('subprocess', 'importlib', 'runpy', 'importlib.util')
               for a in n.names}
    aliases.update({a.asname: a.name for n in ast.walk(tree) if isinstance(n, ast.Import)
                    for a in n.names if a.asname})
    for node in ast.walk(tree):
        names = []
        if isinstance(node, ast.Import):
            names = [a.name for a in node.names]
        elif isinstance(node, ast.ImportFrom):
            names = [node.module or ''] + [a.name for a in node.names]
        elif isinstance(node, ast.Call):
            first, dot, rest = ast.unparse(node.func).partition('.')
            call = aliases.get(first, first) + dot + rest
            fn = call.split('.')[-1]
            kw = {k.arg: k.value for k in node.keywords}
            arg = node.args[0] if node.args else kw.get('name')
            if fn in ('__import__', 'import_module', 'spec_from_file_location'):
                assert isinstance(arg, ast.Constant) and isinstance(arg.value, str), (name, 'unresolved import')
                names = [arg.value]
                if fn == 'spec_from_file_location':
                    names.extend(script_names(node.args[1] if len(node.args) > 1 else kw.get('location')))
            elif fn == 'run_path':
                names = list(script_names(arg or kw.get('path_name')))
                assert len(names) == 1 and names[0] in modules, (name, 'unresolved script')
            elif call in ('subprocess.run', 'subprocess.Popen', 'subprocess.call',
                          'subprocess.check_call', 'subprocess.check_output'):
                argv = node.args[0] if node.args else kw.get('args')
                for command in command_values(argv, tree, parents):
                    names.extend(python_target(command))
        elif isinstance(node, ast.Constant) and isinstance(node.value, str):
            value = node.value
            if value.rsplit('/', 1)[-1] in {'run-record.md', 'STRATEGY.md', 'index.html'}:
                yield 'render_site.py'

        for dep in filter(None, names):
            short = dep.split('.')[-1]
            if short in modules:
                yield modules[short]
            elif levels[name] == 1 and isinstance(node, (ast.Import, ast.ImportFrom, ast.Call)):
                # Imported attributes of a reviewed module are not separate imports.
                if not isinstance(node, ast.ImportFrom) or not node.module or dep == node.module:
                    assert dep.split('.')[0] in sys.stdlib_module_names, (name, dep)


def dependencies(levels, read):
    graph = {p: set(targets(p, read(p), levels)) - {p} for p in levels}
    reverse = sorted((a, b) for a, deps in graph.items() for b in deps if levels[a] < levels[b])
    assert not reverse, reverse
    tuple(TopologicalSorter(graph).static_order())
    return graph


def test_runtime_layers():
    levels = layers()
    dependencies(levels, lambda p: (ROOT / p).read_text(encoding='utf-8'))
    # A script name in a label or a non-Python command is not an invocation.
    for example in ('label = "render_site.py"', 'subprocess.run(["echo", "render_site.py"])',
                    'subprocess.run(["git", "commit", "-m", "bot.gate_post"])'):
        assert not set(targets('kernel/ark.py', example, levels)), example
    for example in ('from importlib import import_module as load; load("bot.gate_post")',
                    'subprocess.run([sys.executable, "-I", "-m", "bot.gate_post"])',
                    'from subprocess import run as launch; launch(("python3", "-m", "bot.gate_post"))',
                    'cmd = [sys.executable, "render_site.py"]; subprocess.run(cmd)',
                    'argv = ("python3", "-m", "bot.gate_post"); subprocess.Popen(args=argv)',
                    'subprocess.run(["python", "-m", name])'):
        with pytest.raises(AssertionError):
            dependencies(levels, lambda p: example if p == 'kernel/ark.py' else '')


@pytest.mark.parametrize('snippet', ['from bot import operations', 'import hermes_adapter',
                                     'importlib.import_module("render_site")', 'open("run-record.md")',
                                     'import tools.fuzzy_match', '__import__(variable)'])
def test_reject_reverse_edges(snippet):
    levels = layers()
    with pytest.raises(AssertionError):
        dependencies(levels, lambda p: snippet if p == GUARD + 'guard_matching.py' else '')


@pytest.mark.parametrize('client,snippet', [
    ('kernel/ark.py', 'subprocess.run(["python", "bot/gate_post.py"])'),
    ('kernel/exports.py', 'from conversions import hermes_adapter'),
    ('bot/operations.py', 'runpy.run_path(script)'),
    ('bot/record_digest.py', 'open("archive/run-record.md")'),
    ('bot/backlog_watch.py', 'import render_site'),
])
def test_reject_upper_layer_calls(client, snippet):
    with pytest.raises(AssertionError):
        dependencies(layers(), lambda p: snippet if p == client else '')


def test_reject_same_layer_cycle():
    code = {'bot/a.py': 'import b', 'bot/b.py': 'import a'}
    with pytest.raises(CycleError):
        dependencies(dict.fromkeys(code, 4), code.get)


def test_watch_and_projection_stay_separate():
    watch, pages = [(ROOT / '.github/workflows' / p).read_text(encoding='utf-8')
                    for p in ('backlog-watch.yml', 'site.yml')]
    assert 'render_site' not in watch and 'gh-pages' not in watch
    assert 'contents: read' in pages and 'contents: write' not in pages and 'git push' not in pages
    assert 'ops-state' in watch and 'ops-state' in pages and 'render_site.py' in pages
