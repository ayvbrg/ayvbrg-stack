import json, os, shutil, time
from pathlib import Path
import pytest

pytestmark = pytest.mark.usefixtures('shipped')
from ayvbrg_hooks.hook import command_text, prompt_notices
from ayvbrg_hooks.rules import load_rules

SAMPLE_RULES = Path(os.environ.get('AYVBRG_SAMPLE_RULES', '/nonexistent'))
RULES = '''
[[command]]
pattern = '\\bgit\\b[^;&|\\n]*\\bworktree\\s+add\\b'
action = "block"
message = "Create worktrees with scripts/create-worktree.sh."
source = "correction-rules.md"

[[command]]
pattern = '\\bgh\\s+pr\\s+(create|edit)\\b'
action = "note"
message = "The PR body needs the six sections."
'''
WORKTREE = 'cd repo && git -C x worktree add ../y'
GH_PR = 'gh pr create --fill'


def jsonl(path, records):
    path.write_text(''.join(json.dumps(r) + '\n' for r in records))
    return str(path)

def put(root, name, text):
    f = root/'.agents/hooks'/name
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text)

@pytest.fixture
def nested(tmp_path):
    "A project with guard rules at its root and a worktree nested two levels down"
    put(tmp_path/'proj', 'rules.toml', RULES)
    cwd = tmp_path/'proj/workspaces/task/repo'
    cwd.mkdir(parents=True)
    return cwd


def claude_pre(cwd, command): return dict(hook_event_name='PreToolUse', session_id='s1', cwd=str(cwd), tool_name='Bash', tool_input=dict(command=command))
def agy_pre(cwd, command): return dict(hookEventName='PreToolUse', conversationId='c1', cwd=str(cwd), toolCall=dict(name='run_command', args=dict(CommandLine=command)))
def pi_payload(cwd, **kw): return dict(cwd=str(cwd), session_id='p1', **kw)
def pi_bash(cwd, command): return pi_payload(cwd, tool_name='bash', tool_input=dict(command=command))


@pytest.mark.parametrize('harness', ['claude', 'codex'])
def test_guard_blocks_from_a_nested_worktree(hook, nested, harness):
    code, out, _ = hook('guard', harness, claude_pre(nested, WORKTREE))
    spec = out['hookSpecificOutput']
    assert code == 0 and spec['hookEventName'] == 'PreToolUse' and spec['permissionDecision'] == 'deny'
    assert 'create-worktree.sh' in spec['permissionDecisionReason'] and 'correction-rules.md' in spec['permissionDecisionReason']

def test_guard_blocks_on_agy_and_pi(hook, nested):
    assert hook('guard', 'agy', agy_pre(nested, WORKTREE))[1]['decision'] == 'deny'
    assert 'create-worktree.sh' in hook('guard', 'pi', pi_bash(nested, WORKTREE))[1]['deny']

def test_guard_note_adds_context_without_denying(hook, nested):
    spec = hook('guard', 'claude', claude_pre(nested, GH_PR))[1]['hookSpecificOutput']
    assert 'permissionDecision' not in spec and 'six sections' in spec['additionalContext']
    assert 'six sections' in hook('guard', 'pi', pi_bash(nested, GH_PR))[1]['context']

def test_agy_note_waits_for_the_next_model_call(hook, nested):
    assert hook('guard', 'agy', agy_pre(nested, GH_PR))[1] == dict(decision='allow')
    out = hook('prompt', 'agy', dict(hookEventName='PreInvocation', conversationId='c1', cwd=str(nested), lastUserInput='hi', initialNumSteps=3))[1]
    assert 'six sections' in out['injectSteps'][0]['systemMessage']['systemMessage']

def test_guard_allows_silently_without_rules(hook, tmp_path):
    assert hook('guard', 'claude', claude_pre(tmp_path, WORKTREE))[:2] == (0, None)
    assert hook('guard', 'agy', agy_pre(tmp_path, WORKTREE))[1] == dict(decision='allow')
    assert hook('guard', 'pi', pi_bash(tmp_path, WORKTREE))[1] == dict(deny=None, context=None)

def test_guard_merges_every_ancestor_and_the_user_file(hook, nested, env):
    put(nested, 'rules.toml', '[[command]]\npattern = "gh pr"\naction = "note"\nmessage = "repo note"\n')
    user = Path(env['XDG_CONFIG_HOME'])/'agents/rules.toml'
    user.parent.mkdir(parents=True, exist_ok=True)
    user.write_text('[[command]]\npattern = "gh"\naction = "note"\nmessage = "user note"\n')
    ctx = hook('guard', 'codex', claude_pre(nested, GH_PR))[1]['hookSpecificOutput']['additionalContext']
    assert ctx.index('repo note') < ctx.index('six sections') < ctx.index('user note')

def test_guard_fails_open_on_a_broken_rule_file(hook, nested):
    put(nested, 'rules.toml', '[[rule]\nbroken')
    code, out, err = hook('guard', 'claude', claude_pre(nested, WORKTREE))
    assert (code, out) == (0, None) and 'ayvbrg-hook guard' in err
    assert hook('guard', 'claude', None, raw='not json')[:2] == (0, None)

@pytest.mark.skipif(not SAMPLE_RULES.is_file(), reason='set AYVBRG_SAMPLE_RULES to a workspace rule file')
def test_sample_workspace_rules(hook, tmp_path):
    hooks = tmp_path/'ws/.agents/hooks'
    hooks.mkdir(parents=True)
    shutil.copy(SAMPLE_RULES, hooks/'rules.toml')
    cwd = tmp_path/'ws/workspaces/task/repo'
    cwd.mkdir(parents=True)
    def decide(cmd): return (hook('guard', 'claude', claude_pre(cwd, cmd))[1] or {}).get('hookSpecificOutput', {})
    for cmd in ('git worktree add ../x main', 'redis-server --port 7000', 'docker run -p 6379:6379 redis:7'): assert decide(cmd).get('permissionDecision') == 'deny', cmd
    assert 'additionalContext' in decide('gh pr create --fill')
    assert decide('git worktree list') == {} and decide('docker run -p 6390:6379 redis:7') == {}


def session(cwd, source, harness='claude', transcript=''):
    if harness == 'agy': return dict(hookEventName='SessionStart', conversationId='c1', cwd=str(cwd))
    return dict(hook_event_name='SessionStart', session_id='s1', cwd=str(cwd), source=source, transcript_path=transcript)

def context(out): return out['hookSpecificOutput']['additionalContext'] if out else None

@pytest.fixture
def project(tmp_path):
    put(tmp_path, 'rules.toml', '[[context]]\nid = "repo-notes"\npath = "repo/**"\nmessage = "REPO-NOTES"\n')
    (tmp_path/'repo').mkdir()
    return tmp_path/'repo'

def read(cwd, path): return dict(hook_event_name='PreToolUse', session_id='s1', cwd=str(cwd), tool_name='Read', tool_input=dict(file_path=str(path)))

def test_session_start_by_source(hook, project):
    compact, resume = (context(hook('session-start', 'claude', session(project, s))[1]) for s in ('compact', 'resume'))
    assert 'worker.md' in compact and 'git status' in resume and 'worker.md' not in resume
    assert hook('session-start', 'claude', session(project, 'startup'))[1] is None
    assert hook('session-start', 'codex', session(project, 'compact'))[1]['hookSpecificOutput']['hookEventName'] == 'SessionStart'

def test_compaction_lets_context_rules_inject_again(hook, project):
    seen = lambda: 'REPO-NOTES' in json.dumps(hook('guard', 'claude', read(project, project/'a.py'))[1] or {})
    assert seen() and not seen()
    hook('session-start', 'claude', session(project, 'resume'))
    assert not seen()
    hook('session-start', 'claude', session(project, 'compact'))
    assert seen()

def test_session_start_context_rules_add_their_text_on_every_start(hook, tmp_path):
    put(tmp_path, 'rules.toml', '[[context]]\nid = "memory"\nwhen = "session-start"\nmessage = "Memory follows."\nfile = "MEMORY.md"\n')
    (tmp_path/'MEMORY.md').write_text('- remembered fact\n')
    start = context(hook('session-start', 'claude', session(tmp_path, 'startup'))[1])
    assert start == 'Memory follows.\n\n- remembered fact\n'
    compact = context(hook('session-start', 'claude', session(tmp_path, 'compact'))[1])
    assert compact.startswith('Memory follows.') and 'worker.md' in compact
    assert 'remembered fact' in hook('session-start', 'pi', dict(cwd=str(tmp_path), session_id='p1', source='startup'))[1]['context']
    assert hook('guard', 'claude', read(tmp_path, tmp_path/'a.txt'))[1] is None

def test_context_message_survives_a_missing_file(hook, tmp_path):
    put(tmp_path, 'rules.toml', '[[context]]\nid = "memory"\nwhen = "session-start"\nmessage = "Memory follows."\nfile = "gone.md"\n')
    assert context(hook('session-start', 'claude', session(tmp_path, 'startup'))[1]) == 'Memory follows.'

def test_claude_resume_after_compaction_rebuilds_context(hook, project, tmp_path):
    started = dict(type='attachment', attachment=dict(hookEvent='SessionStart'))
    after = jsonl(tmp_path/'a.jsonl', [started, dict(type='system', subtype='compact_boundary')])
    before = jsonl(tmp_path/'b.jsonl', [dict(type='system', subtype='compact_boundary'), started])
    rebuilt, plain = (context(hook('session-start', 'claude', session(project, 'resume', transcript=t))[1]) for t in (after, before))
    assert 'worker.md' in rebuilt and 'git status' not in rebuilt and 'git status' in plain


@pytest.mark.parametrize('prompt,n', [('fix the bug', 0), ('why does it fail?', 1), ('please read the spec?', 2), ('  OK. ', 1), ('go!', 1), ('going home', 0),
                                      ('BTW is CI green', 1), ("'", 1), ('.', 1), (';', 1), (',', 1), ('a,', 0)])
def test_prompt_notices(prompt, n, shipped, monkeypatch):
    monkeypatch.setenv('XDG_CONFIG_HOME', shipped['XDG_CONFIG_HOME'])
    assert len(prompt_notices(prompt, 'claude', load_rules([], '/'))) == n

def test_question_notice_differs_by_runner(shipped, monkeypatch):
    monkeypatch.setenv('XDG_CONFIG_HOME', shipped['XDG_CONFIG_HOME'])
    rules = load_rules([], '/')
    assert prompt_notices('why?', 'claude', rules) != prompt_notices('why?', 'codex', rules)

def test_grok_guard_reads_workspace_roots_and_runs_once_for_both_configs(hook, nested, env):
    env['AYVBRG_DEDUPE_SECONDS'] = '30'
    payload = dict(hook_event_name='preToolUse', conversation_id='c1', session_id='c1', cwd='', workspace_roots=[str(nested)], tool_name='Shell', tool_input=dict(command=WORKTREE))
    out = hook('guard', 'cursor', payload)[1]
    assert out['permission'] == 'deny' and 'create-worktree.sh' in out['agent_message']
    again = hook('guard', 'claude', payload)[1]
    assert again['hookSpecificOutput']['permissionDecision'] == 'deny'

def test_cursor_session_start_adds_context(hook, tmp_path):
    put(tmp_path, 'rules.toml', '[[context]]\nwhen = "startup"\nmessage = "Memory follows."\n')
    out = hook('session-start', 'cursor', dict(hook_event_name='sessionStart', conversation_id='c1', cwd=str(tmp_path), session_id='c1'))[1]
    assert out['additional_context'] == 'Memory follows.'

def test_prompt_output_per_harness(hook, tmp_path):
    assert hook('prompt', 'claude', dict(hook_event_name='UserPromptSubmit', session_id='s1', cwd=str(tmp_path), prompt='plain'))[1] is None
    assert hook('prompt', 'codex', dict(hook_event_name='UserPromptSubmit', session_id='s1', cwd=str(tmp_path), prompt='ok'))[1]['hookSpecificOutput']['hookEventName'] == 'UserPromptSubmit'
    assert hook('prompt', 'pi', pi_payload(tmp_path, prompt='why?'))[1]['context']

def test_agy_prompt_notices_once_per_user_turn(hook, tmp_path):
    t = jsonl(tmp_path/'t.jsonl', [dict(step_index=0, type='USER_INPUT', content='<USER_REQUEST>\nwhy?\n</USER_REQUEST>')])
    p = dict(hookEventName='PreInvocation', conversationId='c1', cwd=str(tmp_path), lastUserInput='why?', transcriptPath=t)
    assert hook('prompt', 'agy', p)[1]['injectSteps'] and hook('prompt', 'agy', p)[1] == {}
    jsonl(tmp_path/'t.jsonl', [dict(step_index=0, type='USER_INPUT', content='x'), dict(step_index=5, type='CHECKPOINT')])
    assert 'worker.md' in hook('prompt', 'agy', p)[1]['injectSteps'][0]['systemMessage']['systemMessage']


def batch(transcript, **kw): return dict(hook_event_name='PostToolBatch', session_id='s1', cwd='/', transcript_path=transcript, **kw)

def nudges(hook, harness, payload, n): return [i + 1 for i in range(n) if hook('air', harness, payload)[1] not in (None, {})]

@pytest.fixture
def air_rule(shipped, tmp_path):
    with open(tmp_path/'config/agents/rules.toml', 'a') as f:
        f.write('\n[[air]]\nafter = 8\nevery = 5\nmessage = "{n} quiet rounds.{quote}"\n')

@pytest.fixture
def claude_chat(tmp_path, air_rule):
    return jsonl(tmp_path/'c.jsonl', [dict(type='user', uuid='u1', message=dict(role='user', content='Port the hooks to Codex')),
                                      dict(type='assistant', uuid='a1', message=dict(content=[dict(type='text', text='On it.')]))])

def test_air_nudges_at_8_then_every_5(hook, claude_chat):
    assert nudges(hook, 'claude', batch(claude_chat), 13) == [8, 13]

def test_air_quotes_the_last_request(hook, claude_chat):
    for _ in range(7): hook('air', 'claude', batch(claude_chat))
    ctx = hook('air', 'claude', batch(claude_chat))[1]['hookSpecificOutput']
    assert ctx['hookEventName'] == 'PostToolBatch' and 'Port the hooks to Codex' in ctx['additionalContext']

def test_air_quotes_slash_command_arguments(hook, claude_chat):
    cmd = '<command-message>unslop</command-message>\n<command-name>/unslop</command-name>\n<command-args>check the hook docs</command-args>'
    with open(claude_chat, 'a') as f: f.write(json.dumps(dict(type='user', uuid='u2', message=dict(role='user', content=cmd))) + '\n')
    for _ in range(7): hook('air', 'claude', batch(claude_chat))
    assert 'The request was "check the hook docs"' in hook('air', 'claude', batch(claude_chat))[1]['hookSpecificOutput']['additionalContext']

def test_command_text():
    assert command_text('<command-message>x</command-message>\n<command-name>/x</command-name>\n<command-args></command-args>') == '/x'
    assert command_text('<command-name>/x</command-name>\n<command-args>a</command-args>\nand b') == 'a and b'
    assert command_text('<system-reminder>hi</system-reminder>') == '<system-reminder>hi</system-reminder>'
    assert command_text('<command-name>/x</command-name><command-args>[q1] fix it\n<assistant_citations>[{}]</assistant_citations></command-args>') == '[q1] fix it'

def test_prompt_resets_air(hook, claude_chat):
    for _ in range(7): hook('air', 'claude', batch(claude_chat))
    hook('prompt', 'claude', dict(hook_event_name='UserPromptSubmit', session_id='s1', cwd='/', prompt='more'))
    assert nudges(hook, 'claude', batch(claude_chat), 7) == []

def test_substantive_reply_resets_air(hook, claude_chat):
    for _ in range(7): hook('air', 'claude', batch(claude_chat))
    with open(claude_chat, 'a') as f: f.write(json.dumps(dict(type='assistant', uuid='a2', message=dict(content=[dict(type='text', text='x' * 120)]))) + '\n')
    assert nudges(hook, 'claude', batch(claude_chat), 7) == []

def test_short_reply_does_not_reset_air(hook, claude_chat):
    for _ in range(7): hook('air', 'claude', batch(claude_chat))
    with open(claude_chat, 'a') as f: f.write(json.dumps(dict(type='assistant', uuid='a2', message=dict(content=[dict(type='text', text='ok')]))) + '\n')
    assert nudges(hook, 'claude', batch(claude_chat), 1) == [1]

def test_air_skips_subagents(hook, claude_chat):
    assert nudges(hook, 'claude', batch(claude_chat, agent_id='sub1'), 9) == []

def test_air_per_harness(hook, tmp_path, air_rule):
    codex = dict(hook_event_name='PostToolUse', session_id='x1', cwd='/', transcript_path='')
    agy = dict(hookEventName='PostInvocation', conversationId='g1', cwd='/', lastUserInput='do it')
    pi = pi_payload(tmp_path, request='do it', reply='ok')
    for _ in range(7): hook('air', 'codex', codex); hook('air', 'agy', agy); hook('air', 'pi', pi)
    assert hook('air', 'codex', codex)[1]['hookSpecificOutput']['hookEventName'] == 'PostToolUse'
    assert 'do it' in hook('air', 'agy', agy)[1]['injectSteps'][0]['systemMessage']['systemMessage']
    assert 'do it' in hook('air', 'pi', pi)[1]['context']

def test_air_sweeps_idle_state(hook, env, claude_chat):
    stale = Path(env['XDG_STATE_HOME'])/'agents/air/old.json'
    stale.parent.mkdir(parents=True)
    stale.write_text('{}')
    os.utime(stale, (time.time() - 90000,) * 2)
    hook('air', 'claude', batch(claude_chat))
    assert not stale.exists() and (stale.parent/'s1.json').exists()


SLOP = ("This section describes our comprehensive approach. It isn't just a linter, it's a robust paradigm for quality. "
        "We leverage synergies to foster a vibrant landscape. Additionally, it is crucial to delve into the pivotal tapestry of "
        "innovation, ensuring seamless excellence across the ecosystem while showcasing a testament to our holistic journey.")
CLEAN = "The guard reads every rule file from the current directory up to the root. " * 4

def stop(reply, **kw): return dict(hook_event_name='Stop', session_id='s1', cwd='/', last_assistant_message=reply, **kw)
def submit(): return dict(hook_event_name='UserPromptSubmit', session_id='s1', cwd='/', prompt='next')

def test_slop_findings_arrive_with_the_next_prompt(hook):
    assert hook('stop', 'claude', stop(SLOP))[:2] == (0, None)
    assert 'slopometer' in context(hook('prompt', 'claude', submit())[1]).lower()
    assert hook('prompt', 'claude', submit())[1] is None

def test_slop_passes_clean_or_short_replies(hook):
    hook('stop', 'claude', stop(CLEAN))
    hook('stop', 'claude', stop('Done.'))
    assert hook('prompt', 'claude', submit())[1] is None

def test_slop_on_pi_returns_context(hook, tmp_path):
    assert hook('stop', 'pi', pi_payload(tmp_path, reply=SLOP))[1]['context']


def test_a_call_registered_twice_runs_once(hook, nested, env):
    "Global and project config can both register ayvbrg-hook; the second identical call only repeats the deny"
    env['AYVBRG_DEDUPE_SECONDS'] = '30'
    first, second = (hook('guard', 'claude', claude_pre(nested, WORKTREE)) for _ in range(2))
    assert first[1] == second[1] and 'deny' in json.dumps(first[1])
    notes = [hook('guard', 'claude', claude_pre(nested, GH_PR))[1] for _ in range(2)]
    assert notes[0] and not notes[1]
    raw = json.dumps({**claude_pre(nested, GH_PR), 'session_id': 's2'})
    notes = [hook('guard', 'claude', None, raw=raw + end)[1] for end in ('\n', '')]
    assert notes[0] and not notes[1]


def test_agy_guard_allows_when_it_has_no_objection_or_fails(hook, tmp_path):
    "Antigravity reads a PreToolUse reply without `decision` as a deny"
    assert hook('guard', 'agy', agy_pre(tmp_path, 'ls'))[1] == dict(decision='allow')
    assert hook('guard', 'agy', None, raw='not json')[1] == dict(decision='allow')
