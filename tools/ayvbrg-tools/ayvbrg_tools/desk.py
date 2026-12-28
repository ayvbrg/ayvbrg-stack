"`desk`: see and drive desktop apps through trycua's cua-driver. `capture` names a window and numbers its controls. Actions take that window name and print what changed."

import argparse, itertools, json, re, shlex, subprocess, sys, tempfile, time
from pathlib import Path

__all__ = ['main', 'Window', 'Fail', 'windows', 'find_window', 'open_app', 'to_step']

INSTALL = 'curl -fsSL https://cua.ai/driver/install.sh | bash'
READ = dict(max_elements=1000)  # a diff needs the same limits as the read it follows
MAX_ROWS = 150
SESSION = 'desk'  # snapshots outlive one driver call only under a named session


class Fail(Exception): pass


def call(tool, **args):
    try: r = subprocess.run(['cua-driver', 'call', tool], input=json.dumps(args | dict(session=SESSION)), capture_output=True, text=True, encoding='utf-8')
    except FileNotFoundError: raise Fail(f'cua-driver is not on PATH. Install it with: {INSTALL}') from None
    try: res = json.loads(r.stdout)
    except ValueError: raise Fail((r.stdout + r.stderr).strip() or f'cua-driver call {tool} exited {r.returncode}') from None
    if r.returncode and 'steps' not in res: raise Fail(_why(res))
    return res

def _why(d):
    d = d | (d.get('refusal') or {})
    parts = [d.get('message') or d.get('detail') or d.get('suggestion') or d.get('code') or json.dumps(d), d.get('hint')]
    return ' '.join(dict.fromkeys(p for p in parts if p))


def windows(app=None, **kw):
    "Real windows, frontmost first. An exact app name wins over a partial one, so `Code` does not pick `Xcode`"
    ws = call('list_windows', **(dict(app=app) if app else {}), **kw)['windows']
    ws = [w for w in ws if not w.get('kind') and (w.get('title') or w.get('is_on_screen'))]
    exact = [w for w in ws if app and w['app_name'].lower() == app.lower()]
    return sorted(exact or ws, key=lambda w: (bool(w.get('is_on_screen')), w.get('z_index') or 0), reverse=True)

def find_window(app=None):
    ws = windows(app)
    if not ws: raise Fail(f'no window for {app!r}. Start it with: desk open {shlex.quote(app)}, or list windows with: desk windows' if app else 'no windows found')
    return Window(ws[0]['pid'], ws[0]['window_id'])

def open_app(app, files=(), new=False, timeout=15):
    "Launch `app` in the background and return its window once it has one"
    key = 'bundle_id' if re.fullmatch(r'[\w-]+(\.[\w-]+){2,}', app) else 'name'
    urls = [str(Path(f).resolve()) if Path(f).exists() else f for f in files]
    pid = call('launch_app', **{key: app}, **(dict(urls=urls) if urls else {}), **(dict(creates_new_application_instance=True) if new else {}))['pid']
    end = time.monotonic() + timeout
    while not (ws := windows(pid=pid)):
        if time.monotonic() > end: raise Fail(f'{app} is running as pid {pid} but showed no window in {timeout}s. Check: desk windows')
        time.sleep(.3)
    return Window(pid, ws[0]['window_id'])


class Window:
    "One app window. Its latest snapshot, which row numbers belong to, is kept on disk between commands"
    def __init__(self, pid, window_id):
        self.name, self.target = f'{pid}:{window_id}', dict(pid=pid, window_id=window_id)

    def file(self, suffix):
        d = Path(tempfile.gettempdir())/'desk'
        d.mkdir(exist_ok=True)
        return d/(self.name.replace(':', '-') + suffix)

    def token(self, row):
        f = self.file('.snapshot')
        if not f.exists(): raise Fail(f'window {self.name} has no numbered rows yet. Run: desk capture --window {self.name}')
        return f'{f.read_text()}:{row}'

    def read(self, image=None, diff=False):
        "Read the window, or the window that holds its controls when it is a popup, remember the snapshot, and return the driver's result"
        shot = dict(screenshot_out_file=str(Path(image).absolute())) if image else dict(include_screenshot=False)
        res = call('get_window_state', **self.target, **READ, **shot, **(dict(since='latest') if diff else {}))
        host = res.get('ax_host_window_id')
        if 'snapshot_id' not in res and host not in (None, self.target['window_id']):
            self.__init__(self.target['pid'], host)
            return self.read(image, diff)
        if 'snapshot_id' in res: self.file('.snapshot').write_text(res['snapshot_id'])
        return res

    def calls(self, steps):
        "The driver calls that run `steps` in order: menu items one by one, everything else batched"
        for menu, group in itertools.groupby(steps, key=lambda s: s.get('tool') == 'invoke_menu'):
            if menu: yield from (('invoke_menu', self.target | s['args']) for s in group)
            else: yield 'run_steps', self.target | dict(steps=list(group))

    def act(self, steps):
        "Run `steps`, stopping at the first failure. Returns (result lines, error or None)"
        lines = []
        for tool, args in self.calls(steps):
            try: res = call(tool, **args)
            except Fail as e: return lines, f'{tool}: {e}'
            for s in res.get('steps') or [dict(tool=tool, ok=True, message=res.get('message') or ' > '.join(args['path']))]:
                if not s['ok']: return lines, f"{s['tool']}: {_why(s)}"
                lines.append(' '.join(x for x in ('ok', s['tool'], s.get('message'), s.get('hint')) if x))
        return lines, None


def render(res, win, find=None):
    head = f"{res.get('app_name', '')} {res.get('window_title', '')!r} window={res['pid']}:{res['window_id']}"
    if res.get('screenshot_file_path'): head += f"\nimage: {res['screenshot_file_path']} ({res.get('screenshot_width')}x{res.get('screenshot_height')})"
    if 'snapshot_id' not in res: head += f"\nnote: this window has no readable controls. {res.get('degraded_reason', '')}"
    if res.get('truncated'): head += '\nnote: the driver stopped early, so some controls are missing'
    body = res.get('tree_diff') or res.get('tree_markdown') or ''
    rows = [re.sub(r' ?(?<!_)actions=\[[^\]]*\]', '', r).replace(' []', '') for r in body.splitlines()]
    if 'tree_diff' in res: rows = [r for r in rows if not r.startswith('since ')] if res.get('since_status') == 'diff' else ['no change']
    if find: rows = [r for r in rows if find.lower() in r.lower()] or [f'no row contains {find!r}']
    if len(rows) > MAX_ROWS:
        full = win.file('.txt')
        full.write_text('\n'.join(rows), encoding='utf-8')
        rows = rows[:MAX_ROWS] + [f'... {len(rows) - MAX_ROWS} more rows in {full}; narrow with: desk capture --window {win.name} --find TEXT']
    return '\n'.join([head, *rows])


def _xy(s):
    try: x, y = map(float, s.split(','))
    except ValueError: raise argparse.ArgumentTypeError(f'{s!r} is not X,Y, e.g. 120,300') from None
    return x, y

def _window(s):
    if not re.fullmatch(r'\d+:\d+', s): raise argparse.ArgumentTypeError(f'{s!r} is not PID:ID as printed by `desk capture`')
    return Window(*map(int, s.split(':')))

def to_step(a, win):
    "The driver step for one parsed action"
    args = {}
    if getattr(a, 'on', None) is not None: args['element_token'] = win.token(a.on)
    if getattr(a, 'at', None): args['x'], args['y'] = a.at
    if getattr(a, 'foreground', False): args['delivery_mode'] = 'foreground'
    if a.cmd == 'click':
        if a.button != 'left': args['button'] = a.button
        if a.mod: args['modifier'] = a.mod
        return dict(tool='double_click' if a.double else 'click', args=args)
    if a.cmd == 'type': return dict(tool='type_text', args=args | dict(text=a.text, literal=True))
    if a.cmd == 'set': return dict(tool='set_value', args=args | dict(value=a.value))
    if a.cmd == 'key':
        keys = re.split(r'\+(?=.)', a.keys)
        return dict(tool='hotkey', args=args | dict(keys=keys)) if len(keys) > 1 else dict(tool='press_key', args=args | dict(key=keys[0]))
    if a.cmd == 'scroll': return dict(tool='scroll', args=args | dict(direction=a.direction, amount=a.amount))
    if a.cmd == 'drag': return dict(tool='drag', args=args | dict(from_x=a.start[0], from_y=a.start[1], to_x=a.end[0], to_y=a.end[1]))
    if a.cmd == 'menu': return dict(tool='invoke_menu', args=args | dict(path=a.path))
    return dict(expect=[dict(text=a.text, timeout_ms=int(a.timeout * 1000)) | (dict(gone=True) if a.gone else {})])


def _add(sub, name, help, examples, **kw):
    return sub.add_parser(name, help=help, description=help[0].upper() + help[1:] + '.', formatter_class=argparse.RawDescriptionHelpFormatter,
                          epilog='examples:\n' + '\n'.join(f'  {e}' for e in examples), **kw)

def _actions(sub, parents=()):
    def add(name, help, examples, where=None, foreground=True):
        p = _add(sub, name, help, examples, parents=parents)
        if where:
            g = p.add_mutually_exclusive_group(required=where == 'required')
            g.add_argument('--on', type=int, metavar='N', help='control number from the last capture')
            g.add_argument('--at', type=_xy, metavar='X,Y', help='pixel in the last captured image')
        if foreground: p.add_argument('--foreground', action='store_true', help='bring the window to the front for this action, when background input had no effect')
        return p
    p = add('click', 'click a control or a pixel', ['desk click -w 844:10725 --on 14', 'desk click -w 844:10725 --at 120,300', 'desk click -w 844:10725 --on 14 --double', 'desk click -w 844:10725 --on 14 --button right'], 'required')
    p.add_argument('--button', choices=('left', 'right', 'middle'), default='left')
    p.add_argument('--double', action='store_true')
    p.add_argument('--mod', action='append', metavar='KEY', help='hold cmd, shift, option or ctrl (repeatable)')
    p = add('type', 'insert text at the focus or into a control', ['desk type -w 844:10725 "Hello"', 'desk type -w 844:10725 "Lima" --on 7', 'cat notes.txt | desk type -w 844:10725 --stdin --on 7'], 'optional')
    p.add_argument('text', nargs='?')
    p.add_argument('--stdin', action='store_true', help='read the text from stdin')
    p = add('set', 'replace the value of a field, slider or dropdown', ['desk set -w 844:10725 "Lima" --on 7', 'desk set -w 844:10725 "Landscape" --on 12'], foreground=False)
    p.add_argument('value')
    p.add_argument('--on', type=int, metavar='N', required=True, help='control number from the last capture')
    add('key', 'press a key or shortcut', ['desk key -w 844:10725 return', 'desk key -w 844:10725 cmd+s', 'desk key -w 844:10725 tab --on 7'], 'optional').add_argument('keys')
    p = add('scroll', 'scroll the window or the area under a control', ['desk scroll -w 844:10725 down', 'desk scroll -w 844:10725 down --amount 10 --on 22'], 'optional')
    p.add_argument('direction', choices=('up', 'down', 'left', 'right'))
    p.add_argument('--amount', type=int, default=3, help='notches (default: %(default)s)')
    p = add('drag', 'drag between two pixels of the last captured image', ['desk drag -w 844:10725 --from 100,200 --to 400,200'])
    p.add_argument('--from', dest='start', type=_xy, required=True, metavar='X,Y')
    p.add_argument('--to', dest='end', type=_xy, required=True, metavar='X,Y')
    add('menu', 'run an item of the app menu', ['desk menu -w 844:10725 File "Export As…"', 'desk menu -w 844:10725 View Scientific']).add_argument('path', nargs='+')
    p = add('wait', 'wait until a label or static text (not text inside a field) shows, or is gone', ['desk wait -w 844:10725 "Saved"', 'desk wait -w 844:10725 "Loading" --gone --timeout 5'], foreground=False)
    p.add_argument('text')
    p.add_argument('--gone', action='store_true')
    p.add_argument('--timeout', type=float, default=10, help='seconds, at most 10 (default: %(default)s)')

def parser():
    ap = argparse.ArgumentParser(prog='desk', description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter,
                                 epilog='examples:\n  desk capture Notes\n  desk click -w 844:10725 --on 14\n  desk run -w 844:10725 "click --on 14" "type Hello" "key cmd+s"\n  desk click --help')
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument('--json', action='store_true', help='print JSON instead of text')
    act = argparse.ArgumentParser(add_help=False)
    act.add_argument('-w', '--window', type=_window, required=True, metavar='PID:ID', help='window to act on, as printed by `desk capture`')
    act.add_argument('--image', nargs='?', const='', metavar='PATH', help='also save an image of the window after the action')
    act.add_argument('--dry-run', action='store_true', help='print the driver calls and send nothing')
    sub = ap.add_subparsers(dest='cmd', required=True, metavar='COMMAND')
    p = _add(sub, 'windows', 'list windows, frontmost first', ['desk windows', 'desk windows Safari'], parents=[common])
    p.add_argument('app', nargs='?', help='app name or bundle id')
    p = _add(sub, 'open', 'start an app in the background and capture its window', ['desk open Calculator', 'desk open TextEdit notes.txt', 'desk open Calculator --new'], parents=[common])
    p.add_argument('app', help='app name, bundle id or path')
    p.add_argument('files', nargs='*', help='files, folders or URLs to open with it')
    p.add_argument('--new', action='store_true', help='start a separate instance, so another agent or the user keeps theirs')
    p = _add(sub, 'capture', 'pick a window, save its image and number its controls', ['desk capture', 'desk capture Safari', 'desk capture -w 844:10725', 'desk capture -w 844:10725 --find Save'], parents=[common])
    p.add_argument('app', nargs='?', help='app name or bundle id (default: the frontmost window)')
    p.add_argument('-w', '--window', type=_window, metavar='PID:ID', help='exact window, as printed by `desk windows`')
    p.add_argument('--find', metavar='TEXT', help='print only the rows that contain TEXT')
    p.add_argument('--image', metavar='PATH', help='where to save the image (default: a temporary file that the next capture of this window replaces)')
    _actions(sub, [common, act])
    p = _add(sub, 'run', 'run several actions in order and stop at the first failure', ['desk run -w 844:10725 "click --on 14" "type Hello" "key cmd+s"', 'printf \'click --on 14\\nwait Saved\\n\' | desk run -w 844:10725'], parents=[common, act])
    p.add_argument('steps', nargs='*', help='one action each, written as after `desk`; read from stdin, one per line, when omitted')
    return ap


def _steps(a, ap):
    if a.cmd != 'run':
        if a.cmd == 'type':
            if a.stdin == (a.text is not None): ap.error('type needs TEXT or --stdin, e.g. desk type -w 844:10725 "Hello"')
            if a.stdin: a.text = sys.stdin.read()
        return [to_step(a, a.window)]
    lines = a.steps or ([] if sys.stdin.isatty() else sys.stdin.read().splitlines())
    lines = [l for l in lines if l.strip()]
    if not lines: ap.error('run needs at least one action, e.g. desk run -w 844:10725 "click --on 14" "key cmd+s"')
    rp = argparse.ArgumentParser(prog='desk run:')
    _actions(rp.add_subparsers(dest='cmd', required=True, metavar='ACTION'))
    parsed = [rp.parse_args(shlex.split(l)) for l in lines]
    if any(s.cmd == 'type' and s.text is None for s in parsed): ap.error('type needs TEXT inside run, e.g. desk run -w 844:10725 "type Hello"')
    return [to_step(s, a.window) for s in parsed]


def main(argv=None):
    for f in (sys.stdin, sys.stdout, sys.stderr):
        if hasattr(f, 'reconfigure'): f.reconfigure(encoding='utf-8')
    ap = parser()
    a = ap.parse_args(argv)
    lines, err = [], None
    try:
        if a.cmd == 'windows':
            ws = windows(a.app)
            print(json.dumps(ws, indent=2) if a.json else '\n'.join(f"{w['pid']}:{w['window_id']}\t{w['app_name']}\t{w.get('title') or ''}" for w in ws) or 'no windows')
            return 0
        if a.cmd == 'open': win = open_app(a.app, a.files, a.new)
        elif a.cmd == 'capture': win = a.window or find_window(a.app)
        else:
            win, steps = a.window, _steps(a, ap)
            if a.dry_run:
                for tool, args in win.calls(steps): print(json.dumps({tool: args}))
                return 0
            lines, err = win.act(steps)
        fresh, image = a.cmd in ('open', 'capture'), getattr(a, 'image', None)
        try: res = win.read(image or str(win.file('.png')) if fresh or image is not None else None, diff=not fresh)
        except Fail as e:
            if fresh or err: raise
            print(json.dumps(dict(ok=True, error=None, steps=lines, window=None)) if a.json else '\n'.join([*lines, f'note: the window is gone or unreadable: {e}']))
            return 0
        print(json.dumps(dict(ok=not err, error=err, steps=lines, window=res), indent=2) if a.json else '\n'.join([*lines, render(res, win, getattr(a, 'find', None))]))
    except Fail as e: err = f'{err}\n{e}' if err else str(e)
    if err: print(f'error: {err}', file=sys.stderr)
    return int(bool(err))


if __name__ == '__main__': sys.exit(main())
