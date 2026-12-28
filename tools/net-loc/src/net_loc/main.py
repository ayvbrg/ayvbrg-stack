"`net-loc [BASE]`: net lines of code that HEAD adds over BASE, leaving out tests, comments, docstrings, notebooks, docs, licenses and lock files. BASE defaults to the merge base with origin/main or main."

import argparse, ast, io, re, subprocess, tokenize
from pathlib import PurePosixPath

__all__ = ['main', 'code_lines', 'skipped', 'net_loc']

SKIP_SUFFIXES = {'.md', '.mdx', '.rst', '.txt', '.adoc', '.ipynb', '.lock'}
SKIP_NAMES = {'package-lock.json', 'pnpm-lock.yaml', 'yarn.lock', 'Cargo.lock', 'poetry.lock'}
SKIP_DIRS = {'tests', 'test', '__tests__', 'docs'}
SLASH_COMMENTS = {'.js', '.jsx', '.ts', '.tsx', '.mjs', '.cjs', '.go', '.rs', '.java', '.kt', '.swift', '.c', '.h', '.cc', '.cpp', '.hpp', '.cs', '.css', '.scss'}
_NOT_CODE = {tokenize.COMMENT, tokenize.NL, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT, tokenize.ENDMARKER, tokenize.ENCODING}


def git(*args): return subprocess.run(['git', *args], capture_output=True, text=True, check=True).stdout

def skipped(path):
    p = PurePosixPath(path)
    return (p.suffix in SKIP_SUFFIXES or p.name in SKIP_NAMES or bool(SKIP_DIRS & set(p.parts[:-1]))
            or bool(re.search(r'^test_|_test\.|\.(test|spec)\.|LICEN[CS]E|COPYING|NOTICE', p.name)))


def _plain(src, marks): return sum(1 for l in src.splitlines() if (s := l.strip()) and not s.startswith(marks))

def _python(src):
    try: toks, tree = list(tokenize.generate_tokens(io.StringIO(src).readline)), ast.parse(src)
    except (SyntaxError, tokenize.TokenError): return _plain(src, ('#',))
    docs = set()
    for n in ast.walk(tree):
        body = getattr(n, 'body', None)
        if isinstance(n, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant) and isinstance(body[0].value.value, str):
            docs.update(range(body[0].lineno, body[0].end_lineno + 1))
    return len({l for t in toks if t.type not in _NOT_CODE for l in range(t.start[0], t.end[0] + 1)} - docs)

def code_lines(path, src):
    "Lines of `src` that hold code, by the comment rules of `path`'s language"
    if '\0' in src: return 0
    suffix = PurePosixPath(path).suffix
    if suffix == '.py': return _python(src)
    return _plain(src, ('//', '/*', '*') if suffix in SLASH_COMMENTS else ('--',) if suffix in ('.sql', '.lua') else ('#',))


def default_base():
    ref = next((r for r in ('origin/main', 'main') if subprocess.run(['git', 'rev-parse', '--verify', '--quiet', r], capture_output=True).returncode == 0), 'HEAD')
    return git('merge-base', 'HEAD', ref).strip()


def net_loc(base):
    "(net lines, path) for each code file whose code line count changed between `base` and HEAD"
    out = []
    for line in git('diff', '--name-status', '-M', base, 'HEAD').splitlines():
        status, *paths = line.split('\t')
        old, new = paths[0], paths[-1]
        if skipped(new if status[0] != 'D' else old): continue
        before = 0 if status[0] == 'A' else code_lines(old, git('show', f'{base}:{old}'))
        after = 0 if status[0] == 'D' else code_lines(new, git('show', f'HEAD:{new}'))
        if after != before: out.append((after - before, new))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(prog='net-loc', description=__doc__)
    ap.add_argument('base', nargs='?', help='base revision; the merge base with origin/main or main when omitted')
    base = ap.parse_args(argv).base or default_base()
    rows = net_loc(base)
    for n, path in sorted(rows, key=lambda r: -abs(r[0])): print(f'{n:+6d}  {path}')
    print(f'net-loc {sum(n for n, _ in rows):+d} across {len(rows)} files against {base[:12]}, without tests, comments, docstrings, notebooks, docs, licenses and lock files')
    return 0
