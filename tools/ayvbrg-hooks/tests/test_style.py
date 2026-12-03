import json
from pathlib import Path
import pytest

pytestmark = pytest.mark.usefixtures('shipped')
from ayvbrg_hooks.hook import tool_paths

FAKE_UVX = '''#!/bin/sh
echo "$@" >> "$UVX_LOG"
seen=
for a in "$@"; do
  case "$a" in -*) continue ;; esac
  if [ -n "$seen" ]; then
    i=1; while [ $i -le ${FINDINGS:-1} ]; do echo "# $a:$i: fake finding $i (hint: fake)"; echo "code line"; i=$((i+1)); done
  fi
  [ "$a" = chkstyle ] && seen=1
done
echo "found potential violation(s)"
exit 1
'''


@pytest.fixture
def uvx(env, tmp_path):
    "A fake `uvx` on PATH that prints chkstyle-shaped findings and logs its argv"
    bin = tmp_path/'bin'
    bin.mkdir()
    (bin/'uvx').write_text(FAKE_UVX)
    (bin/'uvx').chmod(0o755)
    env.update(PATH=f"{bin}:{env['PATH']}", UVX_LOG=str(tmp_path/'uvx.log'))
    return tmp_path/'uvx.log'

@pytest.fixture
def proj(tmp_path):
    d = tmp_path/'proj'
    (d/'.git').mkdir(parents=True)
    (d/'pkg').mkdir()
    (d/'pkg/mod.py').write_text('x=1\n')
    return d

def write(cwd, path, **kw): return dict(hook_event_name='PostToolUse', session_id='s1', cwd=str(cwd), tool_name='Write', tool_input=dict(file_path=str(path)), **kw)
def context(out): return out['hookSpecificOutput']['additionalContext']


def test_style_hints_chkstyle_findings_without_a_formatter(hook, uvx, proj):
    ctx = context(hook('style', 'claude', write(proj, proj/'pkg/mod.py'))[1])
    assert ctx.startswith('This project has no Python formatter') and f'{proj}/pkg/mod.py:1: fake finding 1' in ctx
    assert '--fix' not in uvx.read_text() and 'code line' not in ctx

@pytest.mark.parametrize('name, text', [('pyproject.toml', '[project]\nname = "x"\n\n[tool.ruff.lint]\nselect = ["E"]\n'),
                                        ('pyproject.toml', '[tool.black]\nline-length = 100\n'), ('ruff.toml', ''), ('.ruff.toml', ''),
                                        ('.pre-commit-config.yaml', 'repos:\n- repo: https://github.com/astral-sh/ruff-pre-commit\n  hooks:\n  - id: ruff-format\n')])
def test_style_skips_projects_with_a_formatter(hook, uvx, proj, name, text):
    (proj/name).write_text(text)
    assert hook('style', 'claude', write(proj, proj/'pkg/mod.py'))[:2] == (0, None) and not uvx.exists()

def test_style_ignores_formatter_config_above_the_git_root(hook, uvx, proj):
    (proj.parent/'ruff.toml').write_text('')
    assert hook('style', 'claude', write(proj, 'pkg/mod.py'))[1]

def test_style_ignores_other_files_and_pyproject_without_formatter(hook, uvx, proj):
    (proj/'pyproject.toml').write_text('[project]\nname = "ruff-like"\n')
    (proj/'notes.md').write_text('# hi\n')
    assert hook('style', 'claude', write(proj, proj/'notes.md'))[1] is None and not uvx.exists()
    assert hook('style', 'claude', write(proj, proj/'gone.py'))[1] is None and not uvx.exists()
    assert hook('style', 'claude', write(proj, proj/'pkg/mod.py'))[1]

def test_style_caps_findings_at_20(hook, uvx, proj, env):
    env['FINDINGS'] = '30'
    ctx = context(hook('style', 'claude', write(proj, proj/'pkg/mod.py'))[1])
    assert ctx.count('fake finding') == 20

def test_style_shows_each_finding_once_per_session(hook, uvx, proj, env):
    assert 'fake finding 1' in context(hook('style', 'claude', write(proj, proj/'pkg/mod.py'))[1])
    assert hook('style', 'claude', write(proj, proj/'pkg/mod.py'))[1] is None
    env['FINDINGS'] = '2'
    ctx = context(hook('style', 'claude', write(proj, proj/'pkg/mod.py'))[1])
    assert 'fake finding 2' in ctx and 'fake finding 1' not in ctx
    assert 'fake finding 1' in context(hook('style', 'claude', {**write(proj, proj/'pkg/mod.py'), 'session_id': 's2'})[1])

def test_style_is_silent_without_uvx(hook, proj, env):
    env['PATH'] = '/nonexistent'
    assert hook('style', 'claude', write(proj, proj/'pkg/mod.py'))[1] is None


PATCH = '''*** Begin Patch
*** Add File: pkg/new.py
+y=2
*** Update File: pkg/mod.py
@@
-x=1
+x = 1
*** Update File: README.md
*** End Patch'''

def test_codex_apply_patch_paths():
    assert tool_paths(dict(command=PATCH)) == ['pkg/new.py', 'pkg/mod.py', 'README.md']
    assert tool_paths(dict(input=PATCH)) == ['pkg/new.py', 'pkg/mod.py', 'README.md']
    assert tool_paths(dict(command=['apply_patch', PATCH])) == ['pkg/new.py', 'pkg/mod.py', 'README.md']

def test_codex_apply_patch_runs_once_for_every_python_file(hook, uvx, proj):
    (proj/'pkg/new.py').write_text('y=2\n')
    payload = dict(hook_event_name='PostToolUse', session_id='s1', cwd=str(proj), tool_name='apply_patch', tool_input=dict(command=PATCH))
    ctx = context(hook('style', 'codex', payload)[1])
    assert f'{proj}/pkg/new.py:1' in ctx and f'{proj}/pkg/mod.py:1' in ctx and len(uvx.read_text().splitlines()) == 1

def test_agy_style_note_waits_for_the_next_model_call(hook, uvx, proj):
    post = dict(hookEventName='PostToolUse', conversationId='c1', cwd=str(proj), toolCall=dict(name='edit_file', args=dict(Path=str(proj/'pkg/mod.py'))))
    assert hook('style', 'agy', post)[1] == {}
    out = hook('prompt', 'agy', dict(hookEventName='PreInvocation', conversationId='c1', cwd=str(proj), lastUserInput='hi', initialNumSteps=3))[1]
    assert 'fake finding' in json.dumps(out)

def test_pi_style_returns_context(hook, uvx, proj):
    assert 'fake finding' in hook('style', 'pi', dict(cwd=str(proj), session_id='p1', tool_name='edit', tool_input=dict(path='pkg/mod.py')))[1]['context']


def test_style_rule_runs_any_checker(hook, tmp_path):
    d = tmp_path/'web'
    (d/'.git').mkdir(parents=True)
    (d/'.agents/hooks').mkdir(parents=True)
    (d/'.agents/hooks/rules.toml').write_text('''[[style]]\nid = "lint-js"\npath = '**/*.js'\nskip = [{ file = "package.json", content = '"eslint"' }]\nrun = 'for f in {files}; do echo "ISSUE $f:1: no semicolon"; done; echo done'\nmatch = '^ISSUE (.+)$'\nmessage = "Lint findings:"\n''')
    (d/'app.js').write_text('x\n')
    ctx = context(hook('style', 'claude', write(d, d/'app.js'))[1])
    assert ctx == f'Lint findings:\n{d}/app.js:1: no semicolon'
    (d/'package.json').write_text('{"devDependencies": {"eslint": "9"}}')
    assert hook('style', 'claude', dict(write(d, d/'app.js'), session_id='s2'))[1] is None
