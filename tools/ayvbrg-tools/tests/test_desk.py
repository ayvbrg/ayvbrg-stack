import json, sys
import pytest
from ayvbrg_tools import desk

FAKE = r'''#!%s
import json, os, sys
tool, args, log = sys.argv[2], json.load(sys.stdin), os.environ['FAKE_LOG']
open(log, 'a').write(json.dumps([tool, args]) + '\n')
n = sum('get_window_state' in l for l in open(log))
def out(d, rc=0): print(json.dumps(d)); sys.exit(rc)
def win(app, wid, z, **kw): return dict(app_name=app, title=app, pid=wid * 10, window_id=wid, is_on_screen=True, z_index=z) | kw
if tool == 'list_windows':
    ws = [win('Xcode', 1, 9), win('Code', 2, 3), win('Code', 3, 5), win('Code', 4, 8, is_on_screen=False)]
    out(dict(windows=[w for w in ws if args.get('app', '').lower() in w['app_name'].lower() and args.get('pid', w['pid']) == w['pid']]))
if tool == 'launch_app': out(dict(pid=30))
if tool == 'get_window_state':
    if any('Quit' in l for l in open(log)): out(dict(code='window_id_not_found', hint='No window matches that target now.'), 1)
    if args['window_id'] in (5, 6): out(dict(pid=args['pid'], window_id=args['window_id'], tree_markdown='', degraded_reason='ax_window_unresolved') | (dict(ax_host_window_id=3) if args['window_id'] == 5 else {}))
    res = dict(app_name='Code', window_title='main.py', pid=args['pid'], window_id=args['window_id'], snapshot_id=f's{n:08x}')
    if 'since' in args: out(res | dict(since_status='diff', tree_diff='since s1: 1 changed\n~ [7] AXTextField = "Lima" [id=City actions=[press]]'))
    out(res | dict(tree_markdown='\n'.join(f'- [{i}] AXButton (b{i}) [id=b{i} actions=[press]]' for i in range(int(os.environ.get('FAKE_ROWS', 3))))))
if tool == 'invoke_menu': out(dict(status='refused', refusal=dict(code='menu_path_unavailable', message='"Nope" was not found. Items there: "Save"')), 1) if 'Nope' in args['path'] else out(dict(status='ok'))
steps = []
for s in args['steps']:
    bad = s.get('args', {}).get('element_token', '').endswith(':99')
    steps.append(dict(tool=s.get('tool', 'expect'), ok=not bad, message='row 99 is out of range' if bad else 'Sent'))
    if bad: break
out(dict(ok=steps[-1]['ok'], steps=steps), int(not steps[-1]['ok']))
'''


@pytest.fixture
def run(tmp_path, monkeypatch, capsys):
    exe, log = tmp_path/'cua-driver', tmp_path/'log'
    exe.write_text(FAKE % sys.executable)
    exe.chmod(0o755)
    log.touch()
    monkeypatch.setenv('PATH', str(tmp_path))
    monkeypatch.setenv('FAKE_LOG', str(log))
    monkeypatch.setattr(desk.tempfile, 'gettempdir', lambda: str(tmp_path))
    def go(*argv):
        seen = len(log.read_text().splitlines())
        try: rc = desk.main(argv)
        except SystemExit as e: rc = e.code
        out = capsys.readouterr()
        return rc, out.out, out.err, [json.loads(l) for l in log.read_text().splitlines()[seen:]]
    return go


def test_capture_prefers_the_exact_app_name_and_its_front_window(run):
    rc, out, _, _ = run('capture', 'code')
    assert rc == 0 and 'window=30:3' in out
    assert '[1] AXButton (b1) [id=b1]' in out


def test_actions_use_the_newest_snapshot(run):
    run('capture', 'Code')
    _, out, _, first = run('click', '-w', '30:3', '--on', '7')
    _, _, _, second = run('set', '-w', '30:3', 'Lima', '--on', '7')
    assert first[0][1]['steps'] == [dict(tool='click', args=dict(element_token='s00000001:7'))]
    assert second[0][1]['steps'] == [dict(tool='set_value', args=dict(element_token='s00000002:7', value='Lima'))]
    assert '~ [7] AXTextField = "Lima" [id=City]' in out


def test_windows_keep_their_own_row_numbers(run):
    run('capture', '-w', '30:3')
    run('capture', '-w', '20:2')
    _, _, _, calls = run('click', '-w', '30:3', '--on', '1')
    assert calls[0][1]['window_id'] == 3 and calls[0][1]['steps'][0]['args']['element_token'] == 's00000001:1'
    rc, _, err, calls = run('click', '-w', '10:1', '--on', '1')
    assert rc == 1 and 'desk capture --window 10:1' in err and calls == []


def test_run_keeps_order_around_menu_items_and_reads_once(run):
    run('capture', 'Code')
    _, _, _, calls = run('run', '-w', '30:3', 'click --on 1', 'type "a b"', 'menu File "Save As…"', 'key cmd++', 'wait Saved --timeout 2')
    assert [c[0] for c in calls] == ['run_steps', 'invoke_menu', 'run_steps', 'get_window_state']
    assert calls[0][1]['steps'][1]['args'] == dict(text='a b', literal=True)
    assert calls[1][1]['path'] == ['File', 'Save As…']
    assert calls[2][1]['steps'] == [dict(tool='hotkey', args=dict(keys=['cmd', '+'])), dict(expect=[dict(text='Saved', timeout_ms=2000)])]


@pytest.mark.parametrize('bad,reason', [('click --on 99', 'row 99 is out of range'), ('menu File Nope', 'Items there: "Save"')])
def test_a_failed_action_stops_the_run_and_still_shows_the_window(run, bad, reason):
    run('capture', 'Code')
    rc, out, err, calls = run('run', '-w', '30:3', 'key a', bad, 'menu File Save')
    assert rc == 1 and reason in err and 'ok press_key' in out and 'window=30:3' in out
    assert ['File', 'Save'] not in [c[1].get('path') for c in calls]


def test_a_popup_leads_to_the_window_that_holds_its_controls(run):
    rc, out, _, _ = run('capture', '-w', '30:5')
    assert rc == 0 and 'window=30:3' in out and '[1] AXButton (b1)' in out
    rc, out, _, _ = run('capture', '-w', '30:6')
    assert rc == 0 and 'window=30:6' in out and 'no readable controls. ax_window_unresolved' in out


def test_an_action_that_closes_its_window_succeeds(run):
    run('capture', 'Code')
    rc, out, _, _ = run('menu', '-w', '30:3', 'Code', 'Quit')
    assert rc == 0 and out.startswith('ok invoke_menu') and 'the window is gone' in out
    assert run('capture', '-w', '30:3')[0] == 1


def test_dry_run_sends_nothing(run):
    run('capture', 'Code')
    rc, out, _, calls = run('click', '-w', '30:3', '--at', '10,20', '--foreground', '--dry-run')
    assert rc == 0 and calls == []
    assert json.loads(out)['run_steps']['steps'] == [dict(tool='click', args=dict(x=10, y=20, delivery_mode='foreground'))]


def test_a_large_window_overflows_to_a_file(run, monkeypatch, tmp_path):
    monkeypatch.setenv('FAKE_ROWS', '400')
    _, out, _, _ = run('capture', 'Code')
    assert len(out.splitlines()) < 160
    path = out.rsplit(' more rows in ', 1)[1].split(';')[0]
    assert '[399]' not in out and '[399]' in open(path).read()
    assert '[399]' in run('capture', '--find', 'b399')[1]


@pytest.mark.parametrize('argv', [['type', '-w', '30:3'], ['run', '-w', '30:3', 'type']])
def test_type_without_text_sends_nothing(run, argv):
    run('capture', 'Code')
    rc, _, err, calls = run(*argv)
    assert rc == 2 and 'error:' in err and calls == []
