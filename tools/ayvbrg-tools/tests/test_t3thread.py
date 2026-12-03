import hashlib, json, sqlite3, subprocess, sys
import pytest
from ayvbrg_tools.t3thread import brief, connect, export, resolve, threads

TID = 'mcp:abc123'
SCHEMA = '''
create table projection_projects (project_id text primary key, title text);
create table orchestration_v2_projection_threads (thread_id text primary key, project_id text, title text, default_provider text, updated_at text, deleted_at text, payload_json text);
create table orchestration_v2_projection_runs (run_id text primary key, thread_id text, ordinal integer, provider text, status text, payload_json text);
create table orchestration_v2_projection_messages (message_id text primary key, thread_id text, role text, created_at text, payload_json text);
create table orchestration_v2_projection_turn_items (turn_item_id text primary key, thread_id text, ordinal integer, type text, payload_json text);
create table orchestration_v2_projection_plans (plan_id text primary key, thread_id text, run_id text, payload_json text);
create table orchestration_v2_projection_subagents (subagent_id text primary key, thread_id text, status text, child_thread_id text, started_at text, payload_json text);
create table projection_thread_pull_requests (thread_id text, url text, snapshot_json text);
'''


def at(s): return f'2026-12-01T10:00:{s:02d}.000Z'

@pytest.fixture
def db_path(tmp_path):
    path = tmp_path/'state.sqlite'
    db = sqlite3.connect(path)
    db.executescript(SCHEMA)
    db.execute("insert into projection_projects values ('proj-1', 'Demo')")
    payload = dict(branch='feat/x', worktreePath='/w/x', pullRequests=[dict(url='https://github.com/o/r/pull/7', snapshot=dict(state='open', title='feat: x'))])
    db.executemany('insert into orchestration_v2_projection_threads values (?,?,?,?,?,?,?)', [
        (TID, 'proj-1', 'Build x', 'claudeAgent', at(50), None, json.dumps(payload)),
        ('mcp:abd999', 'proj-1', 'Other', 'codex', at(40), None, '{}'),
        ('zzz', 'proj-2', 'Elsewhere', 'pi', at(30), None, '{}'),
        ('mcp:deleted', 'proj-1', 'Gone', 'pi', at(55), at(56), '{}')])
    db.execute("insert into orchestration_v2_projection_runs values ('r1', ?, 1, 'claudeAgent', 'completed', ?)", (TID, json.dumps(dict(modelSelection=dict(model='claude-opus-5-5')))))
    msgs = [('m1', 'user', 1, 'Build feature x end to end'), ('m2', 'assistant', 2, 'Plan: three steps.'), ('m3', 'user', 7, 'Also add tests'), ('m4', 'assistant', 9, 'Done, PR #7 is open.')]
    db.executemany('insert into orchestration_v2_projection_messages values (?,?,?,?,?)', [(m, TID, role, at(s), json.dumps(dict(text=t, runId='r1'))) for m, role, s, t in msgs])
    db.execute('insert into orchestration_v2_projection_messages values (?,?,?,?,?)', ('m5', TID, 'user', at(8).replace('.000', '.500'), json.dumps(dict(text='Update on PR', notification=dict(summary='checks'), runId='r1'))))
    db.execute('insert into orchestration_v2_projection_messages values (?,?,?,?,?)', ('m6', TID, 'user', at(8).replace('.000', '.600'), json.dumps(dict(text='Delegated task finished', delegatedCompletion=dict(state='delivered'), runId='r1'))))
    items = [('user_message', 1, dict(messageId='m1', text='Build feature x end to end')), ('assistant_message', 2, dict(messageId='m2', text='Plan: three steps.')),
             ('command_execution', 3, dict(title=None, input='pytest -q\n# rerun', output='3 passed')), ('reasoning', 4, dict(text='secret thoughts')),
             ('file_change', 5, dict(fileName='/w/x/app.py')), ('dynamic_tool', 6, dict(toolName='Edit', input=dict(file_path='/w/x/lib.py'), output='ok')),
             ('subagent', 7, dict(title='Write tests', status='completed', childThreadId='thread:child', prompt='Write tests', result='Added 3 tests')),
             ('user_message', 8, dict(messageId='m3', text='Also add tests')), ('assistant_message', 9, dict(messageId='m4', text='Done, PR #7 is open.'))]
    db.executemany('insert into orchestration_v2_projection_turn_items values (?,?,?,?,?)', [(f'i{o}', TID, o, k, json.dumps(dict(type=k, runId='r1', startedAt=at(o), **p))) for k, o, p in items])
    db.execute("insert into orchestration_v2_projection_plans values ('p1', ?, 'r1', ?)", (TID, json.dumps(dict(steps=[dict(text='Write code', status='completed'), dict(text='Open PR', status='running')]))))
    db.execute("insert into orchestration_v2_projection_subagents values ('s1', ?, 'completed', 'thread:child', ?, ?)", (TID, at(7), json.dumps(dict(title='Write tests'))))
    db.execute("insert into projection_thread_pull_requests values (?, 'https://github.com/o/r/pull/8', ?)", (TID, json.dumps(dict(state='merged', title='fix: y'))))
    db.commit(); db.close()
    return path


def test_store_opens_read_only(db_path):
    before = hashlib.sha256(db_path.read_bytes()).hexdigest()
    with pytest.raises(sqlite3.OperationalError): connect(db_path).execute('create table x (a)')
    t3(db_path, 'brief', 'mcp:abc')
    assert hashlib.sha256(db_path.read_bytes()).hexdigest() == before

def test_list_is_newest_first_and_filters_by_project(db_path):
    db = connect(db_path)
    assert [r['thread_id'] for r in threads(db)] == [TID, 'mcp:abd999', 'zzz']
    assert [r['thread_id'] for r in threads(db, 'dem')] == [TID, 'mcp:abd999']
    assert [r['thread_id'] for r in threads(db, 'proj-2', 5)] == ['zzz']

def test_resolve_takes_a_unique_prefix(db_path):
    db = connect(db_path)
    assert resolve(db, 'mcp:abc') == TID and resolve(db, 'zz') == 'zzz'
    for ref in ('mcp:ab', 'nope', 'mcp:del'):
        with pytest.raises(SystemExit): resolve(db, ref)

def test_export_markdown_keeps_time_order(db_path):
    md = export(connect(db_path), TID)
    marks = ['Build feature x end to end', 'Plan: three steps.', 'pytest -q', '3 passed', '/w/x/app.py', '`Edit`', 'Write tests', 'Added 3 tests', 'Also add tests', 'Update on PR', 'Done, PR #7 is open.']
    pos = [md.index(m) for m in marks]
    assert pos == sorted(pos) and 'secret thoughts' not in md and 'claude-opus-5-5' in md

def test_export_notebook(db_path, tmp_path):
    out = tmp_path/'t.ipynb'
    t3(db_path, 'export', 'mcp:abc', '--format', 'ipynb', '-o', str(out))
    nb = json.loads(out.read_text())
    code = [c for c in nb['cells'] if c['cell_type'] == 'code']
    assert nb['nbformat'] == 4 and code[0]['source'].startswith('pytest -q') and code[0]['outputs'][0]['text'] == '3 passed'

def test_brief_carries_the_handoff_facts(db_path):
    text = brief(connect(db_path), TID)
    for fact in ('Build feature x end to end', 'Also add tests', 'Done, PR #7 is open.', 'Open PR (running)', 'pull/7', 'pull/8', 'Write tests (completed)', '/w/x/lib.py', '/w/x/app.py', 'pytest -q', 'feat/x'):
        assert fact in text, fact
    assert 'Write code' not in text and 'Update on PR' not in text and 'Delegated task finished' not in text
    assert text == brief(connect(db_path), TID)

def test_brief_fits_the_budget(db_path):
    db = sqlite3.connect(db_path)
    db.execute('update orchestration_v2_projection_messages set payload_json = ? where message_id = ?', (json.dumps(dict(text='goal ' * 5000)), 'm1'))
    db.commit(); db.close()
    text = brief(connect(db_path), TID, budget=300)
    assert len(text) <= 1200 and 'goal goal' in text and 'Done, PR #7 is open.' in text


def t3(db_path, *args):
    r = subprocess.run([sys.executable, '-c', 'import sys; from ayvbrg_tools.t3thread import main; sys.exit(main())', '--db', str(db_path), *args], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout
