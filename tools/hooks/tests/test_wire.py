import json, os, stat
from pathlib import Path
from ayvbrg_hooks.wire import CLAUDE_TOOLS, WIRING, command, wire

BIN = Path('/opt/bin/ayvbrg-hook')
HERDR = dict(matcher='*', hooks=[dict(type='command', command="bash '/h/herdr-agent-state.sh' session", timeout=10)])
REX = dict(hooks=[dict(type='command', command="/bin/sh -c 'rex __internal session-start'", timeout=5)])


def home_with_hooks(tmp_path):
    claude, codex = tmp_path/'.claude/settings.json', tmp_path/'.codex/hooks.json'
    claude.parent.mkdir(); codex.parent.mkdir()
    claude.write_text(json.dumps(dict(model='opus', hooks=dict(SessionStart=[HERDR, REX]))))
    codex.write_text(json.dumps(dict(hooks=dict(SessionStart=[REX]))))
    os.chmod(claude, 0o600)
    return claude, codex

def commands(cfg, event): return [h['command'] for g in cfg['hooks'].get(event, []) for h in g['hooks']]


def test_wire_keeps_other_hooks_and_adds_every_event(tmp_path):
    claude, codex = home_with_hooks(tmp_path)
    assert wire(BIN, home=tmp_path) == 0
    c, x = json.loads(claude.read_text()), json.loads(codex.read_text())
    assert c['model'] == 'opus' and commands(c, 'SessionStart')[:2] == [HERDR['hooks'][0]['command'], REX['hooks'][0]['command']]
    assert commands(x, 'SessionStart')[0] == REX['hooks'][0]['command']
    for harness, cfg in (('claude', c), ('codex', x)):
        for event, name, _ in WIRING[harness]: assert f'{BIN} {event} --harness {harness}' in commands(cfg, name)
    assert c['hooks']['PreToolUse'][-1]['matcher'] == CLAUDE_TOOLS and 'matcher' not in x['hooks']['PreToolUse'][-1]
    assert stat.S_IMODE(claude.stat().st_mode) == 0o600

def test_wire_is_idempotent_and_check_reports_drift(tmp_path, capsys):
    claude, _ = home_with_hooks(tmp_path)
    assert wire(BIN, check=True, home=tmp_path) == 1
    wire(BIN, home=tmp_path)
    first = claude.read_text()
    wire(BIN, home=tmp_path)
    assert claude.read_text() == first and wire(BIN, check=True, home=tmp_path) == 0
    assert wire(Path('/other/ayvbrg-hook'), check=True, home=tmp_path) == 1
    wire(Path('/other/ayvbrg-hook'), home=tmp_path)
    assert BIN.as_posix() not in claude.read_text()

def test_wire_writes_cursor_hooks(tmp_path):
    kept = dict(command='./hooks/audit.sh', timeout=5)
    (tmp_path/'.cursor').mkdir()
    (tmp_path/'.cursor/hooks.json').write_text(json.dumps(dict(version=1, hooks=dict(preToolUse=[kept]))))
    assert wire(BIN, home=tmp_path) == 0
    cursor = json.loads((tmp_path/'.cursor/hooks.json').read_text())
    assert cursor['version'] == 1 and cursor['hooks']['preToolUse'][0] == kept
    assert cursor['hooks']['preToolUse'][1]['matcher'] == WIRING['cursor'][0][2]
    assert 'guard --harness cursor' in cursor['hooks']['preToolUse'][1]['command']
    for event, name, _ in WIRING['cursor']:
        assert any(f'{BIN} {event} --harness cursor' == h['command'] for h in cursor['hooks'][name])
    wire(BIN, home=tmp_path)
    assert json.loads((tmp_path/'.cursor/hooks.json').read_text()) == cursor

def test_wire_writes_the_antigravity_plugin(tmp_path):
    wire(BIN, home=tmp_path)
    plugin = tmp_path/'.gemini/config/plugins/ayvbrg'
    spec = json.loads((plugin/'hooks.json').read_text())['ayvbrg']
    assert json.loads((plugin/'plugin.json').read_text()) == dict(name='ayvbrg')
    assert spec['PreToolUse'][0]['matcher'] == '*' and 'guard --harness agy' in spec['PreToolUse'][0]['hooks'][0]['command']
    assert {'SessionStart', 'PreInvocation', 'PostInvocation', 'Stop'} <= set(spec) and 'prompt --harness agy' in spec['PreInvocation'][0]['command']
    assert spec['PostToolUse'][0]['matcher'] == 'write_file|edit_file' and 'style --harness agy' in spec['PostToolUse'][0]['hooks'][0]['command']


def test_windows_command_runs_in_cmd_powershell_and_git_bash():
    "wire once wrote a single-quoted backslash path on Windows, which cmd and PowerShell refuse to run"
    for bin in (r'C:\Users\me\.local\bin\ayvbrg-hook', r'C:\Users\me\.local\bin\ayvbrg-hook.exe'):
        assert command(bin, 'claude', 'guard', windows=True) == 'C:/Users/me/.local/bin/ayvbrg-hook.exe guard --harness claude'
    assert command(r'C:\Users\A B\ayvbrg-hook', 'agy', 'stop', windows=True) == '"C:/Users/A B/ayvbrg-hook.exe" stop --harness agy'
