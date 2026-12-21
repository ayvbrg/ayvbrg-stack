import json, subprocess, sys
from pathlib import Path
import pytest
from ayvbrg_hooks.rules import glob_match

SAMPLE = r'''
[[command]]
id = "no-pkill-f"
pattern = '\bp(kill|grep)\b[^;&|]*\s-f\b'
unless = '--dry-run'
action = "block"
message = "Kill by PID, not by pattern."
source = "docs/agents/correction-rules.md"

[[command]]
id = "redis-in-workspaces"
pattern = '\bredis-server\b'
cwd = 'workspaces/**'
action = "note"
message = "Use the task's Redis port."

[[mcp]]
id = "pr-read-no-blank"
tool = 'pull_request_read$'
field = "environmentId"
match = '^$'
action = "block"
message = "Pass the environmentId of this thread."

[[mcp]]
id = "thread-needs-project"
tool = 'thread_launch$'
field = "project.id"
missing = true
action = "note"
message = "Name the project."

[[edit]]
id = "anchors-read-only"
path = 'repos/**'
action = "block"
message = "repos/ holds read-only anchors; edit in workspaces/."

[[edit]]
id = "no-print"
path = 'workspaces/**/*.py'
content = '\bprint\('
action = "note"
message = "Use logging."

[[edit]]
id = "adr-immutable"
path = 'docs/adr/*.md'
exists = true
action = "block"
message = "ADRs are immutable; write a new one."

[[edit]]
id = "toc-after"
path = 'docs/**'
when = "after"
action = "note"
message = "Update the TOC."

[[stop]]
id = "memory-committed"
run = "git status --porcelain -- memory/"
action = "block"
message = "Commit memory/ before you stop."

[[context]]
id = "gateway-memory"
path = 'workspaces/*/dashtoon-gateway/**'
file = "memory/gateway.md"

[[context]]
id = "infra-note"
path = 'repos/infra/**'
message = "Infra changes need a plan."
'''


@pytest.fixture
def ws(tmp_path):
    "A workspace root with the sample rules, a git repo for stop checks, and a gateway task worktree"
    root = tmp_path/'ws'
    (root/'.agents/hooks').mkdir(parents=True)
    (root/'.agents/hooks/rules.toml').write_text(SAMPLE)
    for d in ('memory', 'docs/adr', 'repos/anchor', 'repos/infra', 'workspaces/t/dashtoon-gateway/src', 'workspaces/t/studio-chat'): (root/d).mkdir(parents=True)
    (root/'memory/gateway.md').write_text('GATEWAY MEMORY')
    (root/'docs/adr/0001-x.md').write_text('old')
    subprocess.run(['git', 'init', '-q', str(root)], check=True)
    subprocess.run(['git', '-C', str(root), 'add', 'memory'], check=True)
    subprocess.run(['git', '-C', str(root), '-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-qm', 'init'], check=True)
    return root


def pre(cwd, tool, ti, session='s1'): return dict(hook_event_name='PreToolUse', session_id=session, cwd=str(cwd), tool_name=tool, tool_input=ti)
def post(cwd, tool, ti): return dict(hook_event_name='PostToolUse', session_id='s1', cwd=str(cwd), tool_name=tool, tool_input=ti)
def agy(cwd, tool, args): return dict(hookEventName='PreToolUse', conversationId='c1', cwd=str(cwd), toolCall=dict(name=tool, args=args))
def pi(cwd, tool, ti): return dict(cwd=str(cwd), session_id='p1', tool_name=tool, tool_input=ti)
def spec(out): return (out or {}).get('hookSpecificOutput', {})
def denied(out): return spec(out).get('permissionDecision') == 'deny'
def ctx(out): return spec(out).get('additionalContext', '')


@pytest.mark.parametrize('pat, path, hit', [('repos/**', '/r/repos/a/b.py', True), ('repos/**', '/r/repos', True), ('repos/**', '/r/reposx/a', False),
                                            ('workspaces/*/gw/**', '/r/workspaces/t/gw', True), ('workspaces/*/gw/**', '/r/workspaces/a/b/gw/x', False),
                                            ('**/*.py', '/r/a/b/c.py', True), ('*.py', '/r/a/c.py', False), ('/abs/*.md', '/abs/x.md', True), ('repos/**', '/elsewhere/repos/a', False),
                                            ('repos/{infra,studio-chat}/**', '/r/repos/infra/x', True), ('repos/{infra,studio-chat}/**', '/r/repos/personal/x', False),
                                            ('repos/[!p]*/**', '/r/repos/infra/x', True), ('repos/[!p]*/**', '/r/repos/personal/x', False)])
def test_glob_match(pat, path, hit): assert glob_match(pat, path, '/r') is hit


@pytest.mark.parametrize('harness', ['claude', 'codex'])
def test_command_block_and_unless(hook, ws, harness):
    out = hook('guard', harness, pre(ws, 'Bash', dict(command='pkill -f gateway')))[1]
    assert denied(out) and 'PID' in spec(out)['permissionDecisionReason'] and 'correction-rules.md' in spec(out)['permissionDecisionReason']
    assert hook('guard', harness, pre(ws, 'Bash', dict(command='pkill -f gateway --dry-run')))[1] is None

def test_command_on_agy_and_pi(hook, ws):
    assert hook('guard', 'agy', agy(ws, 'run_command', dict(CommandLine='pgrep -f x')))[1]['decision'] == 'deny'
    assert hook('guard', 'pi', pi(ws, 'bash', dict(command='pgrep -f x')))[1]['deny']

def test_command_cwd_glob_uses_a_leading_cd(hook, ws):
    assert hook('guard', 'claude', pre(ws, 'Bash', dict(command='redis-server --port 7001')))[1] is None
    assert 'Redis port' in ctx(hook('guard', 'claude', pre(ws/'workspaces/t/studio-chat', 'Bash', dict(command='redis-server')))[1])
    assert 'Redis port' in ctx(hook('guard', 'claude', pre(ws, 'Bash', dict(command='cd workspaces/t/studio-chat && redis-server')))[1])


T3 = 'mcp__t3-code__pull_request_read'

@pytest.mark.parametrize('ti, blocked', [(dict(environmentId=''), True), (dict(environmentId='env-1'), False), (dict(number=5), False)])
def test_mcp_field_match(hook, ws, ti, blocked): assert denied(hook('guard', 'claude', pre(ws, T3, ti))[1]) is blocked

def test_mcp_missing_field_and_runner_shapes(hook, ws):
    assert 'Name the project' in ctx(hook('guard', 'claude', pre(ws, 'mcp__t3__thread_launch', dict(title='x')))[1])
    assert hook('guard', 'claude', pre(ws, 'mcp__t3__thread_launch', dict(project=dict(id='p'))))[1] is None
    assert denied(hook('guard', 'codex', pre(ws, T3, dict(environmentId='')))[1])
    assert hook('guard', 'agy', agy(ws, 'pull_request_read', dict(environmentId='')))[1]['decision'] == 'deny'
    assert hook('guard', 'pi', pi(ws, T3, dict(environmentId='')))[1]['deny']

def test_mcp_tool_with_a_command_field_is_not_a_shell_command(hook, ws):
    assert hook('guard', 'claude', pre(ws, 'mcp__x__run', dict(command='pkill -f x')))[1] is None


def test_edit_before_blocks_writes_on_every_runner(hook, ws):
    target = ws/'repos/anchor/app.py'
    assert denied(hook('guard', 'claude', pre(ws, 'Write', dict(file_path=str(target), content='x')))[1])
    assert denied(hook('guard', 'codex', pre(ws, 'apply_patch', dict(command='*** Begin Patch\n*** Update File: repos/anchor/app.py\n+x\n*** End Patch')))[1])
    assert hook('guard', 'agy', agy(ws, 'edit_file', dict(Path=json.dumps(str(target)), Replacement='"x"')))[1]['decision'] == 'deny'
    assert hook('guard', 'pi', pi(ws, 'edit', dict(path='repos/anchor/app.py', newText='x')))[1]['deny']

def test_edit_rules_skip_reads(hook, ws):
    assert not denied(hook('guard', 'claude', pre(ws, 'Read', dict(file_path=str(ws/'repos/anchor/app.py'))))[1])

def test_edit_content_and_exists(hook, ws):
    py = ws/'workspaces/t/studio-chat/m.py'
    assert 'logging' in ctx(hook('guard', 'claude', pre(ws, 'Edit', dict(file_path=str(py), old_string='a', new_string='print(1)')))[1])
    assert hook('guard', 'claude', pre(ws, 'Edit', dict(file_path=str(py), old_string='a', new_string='log(1)')))[1] is None
    assert denied(hook('guard', 'claude', pre(ws, 'Write', dict(file_path=str(ws/'docs/adr/0001-x.md'), content='new')))[1])
    assert not denied(hook('guard', 'claude', pre(ws, 'Write', dict(file_path=str(ws/'docs/adr/0002-y.md'), content='new')))[1])

def test_edit_after_notes_on_style(hook, ws):
    assert 'Update the TOC' in ctx(hook('style', 'claude', post(ws, 'Write', dict(file_path=str(ws/'docs/guide.md'), content='x')))[1])
    assert 'TOC' not in json.dumps(hook('guard', 'claude', pre(ws, 'Write', dict(file_path=str(ws/'docs/guide.md'), content='x')))[1])


def stop(ws, **kw): return dict(hook_event_name='Stop', session_id='s1', cwd=str(ws), last_assistant_message='Done.', **kw)
def submit(ws): return dict(hook_event_name='UserPromptSubmit', session_id='s1', cwd=str(ws), prompt='next')

def test_stop_passes_when_the_check_prints_nothing(hook, ws): assert hook('stop', 'claude', stop(ws))[:2] == (0, None)

@pytest.mark.parametrize('harness', ['claude', 'codex'])
def test_stop_block_asks_to_continue_once(hook, ws, harness):
    (ws/'memory/new.md').write_text('x')
    out = hook('stop', harness, stop(ws))[1]
    assert out['decision'] == 'block' and 'Commit memory/' in out['reason'] and 'memory/new.md' in out['reason']
    assert hook('stop', harness, stop(ws, stop_hook_active=True))[1] is None
    assert 'Commit memory/' in ctx(hook('prompt', harness, submit(ws))[1])

def test_stop_on_agy_and_pi(hook, ws):
    (ws/'memory/new.md').write_text('x')
    base = dict(hookEventName='Stop', conversationId='c1', cwd=str(ws))
    assert hook('stop', 'agy', base)[1]['decision'] == 'continue'
    assert hook('stop', 'agy', dict(base, continuationActive=True))[1] == {}
    assert 'Commit memory/' in hook('stop', 'pi', dict(cwd=str(ws), session_id='p1', reply='Done.'))[1]['deny']

def test_stop_note_waits_for_the_next_prompt(hook, ws):
    (ws/'.agents/hooks/rules.toml').write_text('[[stop]]\nrun = "echo pending"\naction = "note"\nmessage = "Check the queue."\n')
    assert hook('stop', 'claude', stop(ws))[1] is None
    assert 'Check the queue.\n\npending' in ctx(hook('prompt', 'claude', submit(ws))[1])


GW = 'workspaces/t/dashtoon-gateway/src/app.py'

def test_context_once_per_session(hook, ws):
    first = hook('guard', 'claude', pre(ws, 'Read', dict(file_path=str(ws/GW))))[1]
    assert ctx(first) == 'GATEWAY MEMORY'
    assert hook('guard', 'claude', pre(ws, 'Read', dict(file_path=str(ws/GW))))[1] is None
    assert ctx(hook('guard', 'claude', pre(ws, 'Read', dict(file_path=str(ws/GW)), session='s2'))[1]) == 'GATEWAY MEMORY'

def test_context_from_shell_cwd_and_message(hook, ws):
    assert ctx(hook('guard', 'claude', pre(ws, 'Bash', dict(command='cd workspaces/t/dashtoon-gateway && ls')))[1]) == 'GATEWAY MEMORY'
    assert ctx(hook('guard', 'codex', pre(ws/'repos/infra', 'Bash', dict(command='ls')))[1]) == 'Infra changes need a plan.'
    assert hook('guard', 'claude', pre(ws/'workspaces/t/studio-chat', 'Bash', dict(command='ls'), session='s3'))[1] is None

def test_context_waits_on_agy_and_returns_on_pi(hook, ws):
    assert hook('guard', 'agy', agy(ws, 'read_file', dict(Path=str(ws/GW))))[1] == dict(decision='allow')
    out = hook('prompt', 'agy', dict(hookEventName='PreInvocation', conversationId='c1', cwd=str(ws), lastUserInput='hi', initialNumSteps=3))[1]
    assert 'GATEWAY MEMORY' in json.dumps(out)
    assert hook('guard', 'pi', pi(ws, 'read', dict(path=GW)))[1]['context'] == 'GATEWAY MEMORY'


@pytest.fixture
def rules_cli(env):
    def call(*args, cwd):
        r = subprocess.run([sys.executable, '-c', 'import sys; from ayvbrg_hooks.hook import main; sys.exit(main())', 'rules', *args],
                           capture_output=True, text=True, env=env, cwd=cwd)
        return r.returncode, r.stdout, r.stderr
    return call

def test_rules_render_markdown_and_json(rules_cli, ws):
    code, md, _ = rules_cli(cwd=ws)
    assert code == 0 and md.startswith('| id | kind | trigger | action | message | source |')
    assert len(md.splitlines()) == 2 + 11 and r'`\bp(kill\|grep)\b[^;&\|]*\s-f\b` unless `--dry-run`' in md
    assert '| gateway-memory | context | `workspaces/*/dashtoon-gateway/**` | inject | file `memory/gateway.md` |' in md
    rows = json.loads(rules_cli('--format', 'json', cwd=ws)[1])
    assert [r['kind'] for r in rows].count('edit') == 4 and rows[0]['source'] == 'docs/agents/correction-rules.md'

def test_rules_check_and_write(rules_cli, ws):
    doc = ws/'rules.md'
    doc.write_text('# Rules\n\n<!-- rules:begin -->\nold\n<!-- rules:end -->\n\nAfter.\n')
    assert rules_cli('--check', str(doc), cwd=ws)[0] == 1
    assert rules_cli('--write', str(doc), cwd=ws)[0] == 0
    assert '| no-pkill-f |' in doc.read_text() and doc.read_text().endswith('<!-- rules:end -->\n\nAfter.\n')
    before = doc.read_text()
    assert rules_cli('--write', str(doc), cwd=ws)[0] == 0 and doc.read_text() == before
    assert rules_cli('--check', str(doc), cwd=ws)[:2] == (0, f'{doc}: rules table is current (11 rules)\n')
    doc.write_text('no markers\n')
    code, _, err = rules_cli('--check', str(doc), cwd=ws)
    assert code == 1 and 'rules:begin' in err

def test_rules_reports_invalid_rules(rules_cli, ws):
    (ws/'.agents/hooks/rules.toml').write_text('[[command]]\nid = "bad"\npattern = "("\naction = "deny"\n')
    code, _, err = rules_cli(cwd=ws)
    assert code == 1 and 'bad regex in `pattern`' in err and 'missing `message`' in err and '`action` must be block or note' in err

def test_session_start_context_needs_no_path(rules_cli, ws):
    (ws/'.agents/hooks/rules.toml').write_text('[[context]]\nid = "m"\nwhen = "session-start"\nmessage = "hi"\n\n[[context]]\nid = "x"\nwhen = "later"\npath = "a/**"\nmessage = "hi"\n')
    code, out, err = rules_cli(cwd=ws)
    assert code == 1 and '[[context]] x: `when` must be session-start, startup, resume, compact, or absent' in err and '[[context]] m' not in err

def test_glob_match_expands_home(monkeypatch, tmp_path):
    monkeypatch.setenv('HOME', str(tmp_path))
    assert glob_match('~/{.claude/projects,.codex/sessions}/**', f'{tmp_path}/.codex/sessions/2026/a.jsonl', '/r')

@pytest.mark.parametrize('cmd, blocked', [('pip install requests', True), ('cat > Dockerfile <<EOF\nRUN pip install x\nEOF', False), ('docker exec app pip install x', False), ('source .venv/bin/activate && pip install -e .', False), ('.venv/bin/pip install x', False), ('python3 -m pip install x', True), ('uv pip install x', False), ('uv run --with x python a.py', False)])
def test_global_rules(cmd, blocked, monkeypatch, tmp_path):
    import shutil
    from pathlib import Path
    from ayvbrg_hooks.rules import command_hits, load_rules
    (tmp_path/'agents').mkdir()
    shutil.copy(Path(__file__).parents[3]/'hooks/rules.toml', tmp_path/'agents/rules.toml')
    monkeypatch.setenv('XDG_CONFIG_HOME', str(tmp_path))
    assert any(r['action'] == 'block' for r in command_hits(load_rules([str(tmp_path)], str(tmp_path)), cmd, '/tmp')) is blocked

def test_no_rules_means_no_hook_text(hook, tmp_path):
    p = dict(session_id='s1', cwd=str(tmp_path))
    assert hook('prompt', 'claude', dict(p, hook_event_name='UserPromptSubmit', prompt='.'))[1] is None
    assert hook('session-start', 'claude', dict(p, hook_event_name='SessionStart', source='compact'))[1] is None

def test_prompt_and_air_rules_come_from_config(hook, ws):
    (ws/'.agents/hooks/rules.toml').write_text('[[prompt]]\nid = "ship"\npattern = "^ship it$"\nmessage = "SHIP"\n\n[[air]]\nafter = 2\nevery = 1\nmessage = "ROUND {n}"\n')
    p = dict(session_id='s1', cwd=str(ws))
    assert 'SHIP' in json.dumps(hook('prompt', 'claude', dict(p, hook_event_name='UserPromptSubmit', prompt='ship it'))[1])
    rounds = [hook('air', 'claude', dict(p, hook_event_name='PostToolBatch'))[1] for _ in range(3)]
    assert rounds[0] is None and 'ROUND 2' in json.dumps(rounds[1]) and 'ROUND 3' in json.dumps(rounds[2])


HEREDOC_RULES = r'''
[[command]]
id = "no-killall"
pattern = '\bkillall\b'
heredocs = false
action = "block"
message = "Kill one PID."

[[command]]
id = "no-at-bot"
pattern = '@bot\b'
action = "block"
message = "Leave the bot out."
'''

@pytest.mark.parametrize('cmd, blocked', [
    ("cat > notes.md <<'EOF'\nnever run killall\nEOF", False),
    ('git commit -m "$(cat <<\'EOF\'\ndocs: killall is banned\nEOF\n)"', False),
    ("cat > notes.md <<'EOF'\ntext\nEOF\nkillall node", True),
    ('killall node <<EOF\ntext\nEOF', True),
    ("bash <<'EOF'\nkillall node\nEOF", True),
    ("cat <<'EOF' | ssh host sh\nkillall node\nEOF", True),
    ("cat <<EOF\nnever closed killall", True),
    ("grep x <<< 'killall'", True),
    ('gh pr comment 1 --body "$(cat <<\'EOF\'\n@bot review\nEOF\n)"', True)])
def test_heredocs_false_reads_the_command_without_heredoc_bodies(hook, ws, cmd, blocked):
    (ws/'.agents/hooks/rules.toml').write_text(HEREDOC_RULES)
    assert denied(hook('guard', 'claude', pre(ws, 'Bash', dict(command=cmd)))[1]) is blocked

def test_each_fired_rule_is_logged_once_without_the_command(hook, ws, env):
    hook('guard', 'claude', pre(ws, 'Bash', dict(command='pkill -f gateway-secret')))
    hook('guard', 'claude', pre(ws, 'Bash', dict(command='ls')))
    hook('guard', 'claude', pre(ws, 'Read', dict(file_path=str(ws/'repos/infra/a.tf'))))
    logs = list((Path(env['XDG_STATE_HOME'])/'agents/fires').glob('*.jsonl'))
    rows = [json.loads(l) for l in logs[0].read_text().splitlines()]
    assert len(logs) == 1 and [(r['rule'], r['action'], r['event'], r['session']) for r in rows] == [('no-pkill-f', 'block', 'guard', 's1'), ('infra-note', 'inject', 'guard', 's1')]
    assert rows[0]['file'] == str(ws/'.agents/hooks/rules.toml') and 'gateway-secret' not in logs[0].read_text()

@pytest.mark.parametrize('harness, tool', [('claude', 'Agent'), ('claude', 'Task'), ('codex', 'spawn_agent'), ('cursor', 'Task')])
def test_native_subagents_blocked_only_under_t3(shipped, tmp_path, harness, tool):
    def guard(t3):
        e = {**shipped, 'T3CODE_THREAD_ID': t3}
        r = subprocess.run([sys.executable, '-c', 'import sys; from ayvbrg_hooks.hook import main; sys.exit(main())', 'guard', '--harness', harness],
                           input=json.dumps({**pre(tmp_path, tool, dict(prompt='x')), **(dict(hook_event_name='preToolUse') if harness == 'cursor' else {})}), capture_output=True, text=True, env=e)
        return r.stdout
    assert 'delegate_task' in guard('thread-1') and 'delegate_task' not in guard('')
