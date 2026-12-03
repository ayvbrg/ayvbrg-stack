import os, subprocess
from ayvbrg_tools.netloc import code_lines, net_loc

PY = '''"""Module docstring
over two lines."""
import os

# a comment
def f(x):
    """Docstring."""
    return x + 1  # trailing comment
'''


def test_code_lines_drop_comments_docstrings_and_blanks():
    assert code_lines('a.py', PY) == 3
    assert code_lines('a.ts', '// note\nconst a = 1;\n/* block\n * more */\nexport { a };\n') == 2
    assert code_lines('a.sh', '#!/bin/sh\n# note\necho hi\n') == 1


def git(cwd, *args): subprocess.run(['git', *args], cwd=cwd, check=True, capture_output=True)

def test_net_loc_counts_code_only(tmp_path):
    git(tmp_path, 'init', '-q', '-b', 'main')
    git(tmp_path, 'config', 'user.email', 't@example.com'); git(tmp_path, 'config', 'user.name', 't')
    (tmp_path/'app.py').write_text('a = 1\nb = 2\n')
    (tmp_path/'gone.py').write_text('x = 1\n')
    git(tmp_path, 'add', '.'); git(tmp_path, 'commit', '-qm', 'base')
    (tmp_path/'app.py').write_text('a = 1\n# why\nb = 2\nc = 3\n')
    (tmp_path/'new.py').write_text(PY)
    os.remove(tmp_path/'gone.py')
    (tmp_path/'tests').mkdir()
    (tmp_path/'tests/test_app.py').write_text('def test(): pass\n' * 5)
    (tmp_path/'README.md').write_text('words\n' * 9)
    (tmp_path/'nb.ipynb').write_text('{}\n')
    (tmp_path/'VENDOR-LICENSE').write_text('Apache\n' * 9)
    git(tmp_path, 'add', '.'); git(tmp_path, 'commit', '-qm', 'change')
    cwd = os.getcwd()
    try:
        os.chdir(tmp_path)
        rows = dict((p, n) for n, p in net_loc('HEAD~1'))
    finally: os.chdir(cwd)
    assert rows == {'app.py': 1, 'new.py': 3, 'gone.py': -1}
