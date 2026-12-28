"Load `.agents/hooks/rules.toml` files and match their `command`, `mcp`, `edit`, `stop` and `context` rules; `ayvbrg-hook rules` prints them."

import argparse, json, os, re, subprocess, sys, tomllib
from pathlib import Path

__all__ = ['KINDS', 'project_files', 'load_rules', 'glob_match', 'say', 'fired', 'of', 'first', 'rule_key', 'without_heredocs', 'command_hits', 'mcp_hits', 'edit_hits', 'stop_hits', 'prompt_hits', 'context_hits', 'start_hits', 'context_text', 'main']

KINDS = 'command', 'mcp', 'edit', 'stop', 'context', 'prompt', 'air', 'slop', 'style'
STARTS = 'session-start', 'startup', 'resume', 'compact'
STOP_TIMEOUT, STOP_LINES = 10, 20
BEGIN, END = '<!-- rules:begin -->', '<!-- rules:end -->'


def config_home(): return Path(os.environ.get('XDG_CONFIG_HOME') or Path.home()/'.config')

def project_files(cwd, name):
    "Every `.agents/hooks/<name>` from `cwd` up to the root, nearest first"
    d = Path(cwd or '.').absolute()
    return [f for p in (d, *d.parents) if (f := p/'.agents/hooks'/name).is_file()]


def load_rules(starts, cwd):
    "Every rule from the `rules.toml` files above each directory in `starts`, nearest first, then the user's; each rule gains `_kind`, `_root` and `_file`"
    files = [f for s in starts for f in project_files(s, 'rules.toml')]
    if (user := config_home()/'agents/rules.toml').is_file(): files.append(user)
    out = []
    for f in dict.fromkeys(files):
        root = f.parents[2] if f.parent.parent.name == '.agents' else Path(cwd).absolute()
        text = f.read_text()
        spec = tomllib.loads(text)
        spec = {k: iter(spec.get(k, [])) for k in KINDS}
        # tomllib groups tables by kind, so the headers give the order the file wrote them in
        out += [dict(next(spec[k]), _kind=k, _root=root, _file=f) for k in re.findall(r'^\s*\[\[\s*(\w+)\s*\]\]', text, re.M) if k in KINDS]
    return out


_GLOB = {'**/': '(?:.*/)?', '/**': '(?:/.*)?', '**': '.*', '*': '[^/]*', '?': '[^/]'}

def glob_match(pat, path, root):
    "True when absolute `path` matches glob `pat`; a relative `pat` matches only paths under `root`, and `~/` is the home directory. `**` crosses directories, `*` does not, `dir/**` matches `dir` too, and `{a,b}` and `[...]` work as in shells"
    pat = os.path.expanduser(pat)
    if not os.path.isabs(pat):
        path = os.path.relpath(path, root)
        if path == '..' or path.startswith('../'): return False
    rx = ''.join(_glob_rx(t) for t in re.split(r'(\*\*/|/\*\*$|\*\*|\*|\?|\{[^}]*\}|\[[^\]]*\])', pat))
    return re.fullmatch(rx, path) is not None

def _glob_rx(t):
    "Regex for one glob token: wildcards, `{a,b}` alternatives, `[...]` classes (`[!...]` negates), else literal text"
    if t in _GLOB: return _GLOB[t]
    if t[:1] == '{' and t[-1:] == '}': return '(?:' + '|'.join(map(re.escape, t[1:-1].split(','))) + ')'
    if t[:1] == '[' and t[-1:] == ']' and len(t) > 2: return '[' + ('^' + t[2:-1] if t[1] == '!' else t[1:-1]) + ']'
    return re.escape(t)


fired = []

def say(r, extra=''):
    "A rule's message, any `extra` output, then its source; the rule joins `fired`, which the hook writes to its fire log"
    fired.append(r)
    return r['message'] + (f'\n\n{extra}' if extra else '') + (f"\nRule source: {r['source']}" if r.get('source') else '')

def of(rules, kind): return [r for r in rules if r['_kind'] == kind]

_of = of

def first(rules, kind):
    "The nearest rule of `kind`, or None; `air`, `slop` and `style` take one"
    return next(iter(_of(rules, kind)), None)


def prompt_hits(rules, prompt, harness):
    "`prompt` rules whose `pattern` matches `prompt` and whose `harness`, when set, names `harness`"
    return [r for r in _of(rules, 'prompt') if re.search(r['pattern'], prompt) and harness in r.get('harness', [harness])]


_HEREDOC = re.compile(r'''(?m)^(?P<open>.*?(?<!<)<<-?[ \t]*(?P<q>['"]?)(?P<tag>\w+)(?P=q).*)\n(?s:.*?)^[ \t]*(?P=tag)[ \t]*$\n?''')
_SHELL = re.compile(r'(^|[\s;&|(/])((ba|z|da|k)?sh|ssh)(\s|$)')

def without_heredocs(cmd):
    "`cmd` with each heredoc body cut out, keeping the line that opens it; a body fed to a shell is code and stays"
    return _HEREDOC.sub(lambda m: m[0] if _SHELL.search(m['open']) else m['open'] + '\n', cmd)

def command_hits(rules, cmd, cwd):
    "`command` rules whose `pattern` matches shell command `cmd`, run in `cwd`; a rule with `heredocs = false` reads `cmd` without heredoc bodies"
    bare = without_heredocs(cmd)
    def hit(r):
        text = cmd if r.get('heredocs', True) else bare
        return re.search(r['pattern'], text) and not (r.get('unless') and re.search(r['unless'], text))
    return [r for r in _of(rules, 'command') if hit(r) and (not r.get('cwd') or glob_match(r['cwd'], cwd, r['_root']))]


_MISSING = object()

def _dig(o, dotted):
    for k in dotted.split('.'):
        if not isinstance(o, dict) or k not in o: return _MISSING
        o = o[k]
    return o

def _mcp_hit(r, tool, ti):
    if r.get('env') and not os.environ.get(r['env']): return False
    if not re.search(r['tool'], tool): return False
    v = _dig(ti, r['field']) if r.get('field') else ti
    if v is _MISSING: return bool(r.get('missing'))
    if not r.get('match'): return not r.get('missing')
    return bool(re.search(r['match'], v if isinstance(v, str) else json.dumps(v)))

def mcp_hits(rules, tool, ti):
    "`mcp` rules whose `tool` matches tool name `tool`, whose `env` variable, when set, is non-empty, and whose `field`, `match` and `missing` hold for tool input `ti`"
    return [r for r in _of(rules, 'mcp') if _mcp_hit(r, tool, ti)]


def edit_hits(rules, when, paths, text):
    "`edit` rules for phase `when` that match one of absolute `paths` and, with `content`, the new text"
    def hit(r, p):
        exists = r.get('exists')
        return glob_match(r['path'], p, r['_root']) and (exists is None or exists == os.path.exists(p)) and (not r.get('content') or re.search(r['content'], text))
    return [r for r in _of(rules, 'edit') if r.get('when', 'before') == when and any(hit(r, p) for p in paths)]


def stop_hits(rules):
    "(rule, output) for each `stop` rule whose `run` prints something; a failing or slow check counts as passing"
    out = []
    for r in _of(rules, 'stop'):
        try: res = subprocess.run(['sh', '-c', r['run']], cwd=r['_root'], capture_output=True, text=True, timeout=STOP_TIMEOUT)
        except (OSError, subprocess.TimeoutExpired): continue
        if res.stdout.strip(): out.append((r, '\n'.join(res.stdout.strip().splitlines()[:STOP_LINES])))
    return out


def rule_key(r): return r.get('id') or f"{r['_file']}:{r.get('path') or r.get('file')}"

def _at_start(r): return r.get('when') in STARTS

def context_hits(rules, paths, seen):
    "`context` rules not in `seen` whose `path` matches one of absolute `paths`"
    return [r for r in _of(rules, 'context') if not _at_start(r) and rule_key(r) not in seen and any(glob_match(r['path'], p, r['_root']) for p in paths)]

def start_hits(rules, kind):
    "`context` rules for a session start of `kind` (startup, resume or compact): `when` is that kind or `session-start`"
    return [r for r in _of(rules, 'context') if r.get('when') in ('session-start', kind)]

def context_text(r):
    "A `context` rule's message, then its file text when the file exists"
    try: body = (r['_root']/r['file']).read_text() if r.get('file') else ''
    except OSError: body = ''
    text = '\n\n'.join(filter(None, [r.get('message'), body]))
    if text: fired.append(r)
    return text + (f"\nRule source: {r['source']}" if text and r.get('source') else '')


REQUIRED = dict(command=('pattern', 'message'), mcp=('tool', 'message'), edit=('path', 'message'), stop=('run', 'message'), context=('path',),
                prompt=('pattern', 'message'), air=('after', 'every', 'message'), slop=('worst', 'density', 'message'), style=('path', 'run', 'message'))
REGEXES = dict(command=('pattern', 'unless'), mcp=('tool', 'match'), edit=('content',), stop=(), context=(), prompt=('pattern',), air=(), slop=(), style=('match',))
ACTIONS = ('block', 'note')

def problems(r):
    "What is wrong with rule `r`, as short phrases"
    k, out = r['_kind'], []
    out += [f'missing `{f}`' for f in REQUIRED[k] if not r.get(f) and not (k == 'context' and _at_start(r))]
    if k == 'context' and r.get('when', 'session-start') not in STARTS: out.append('`when` must be session-start, startup, resume, compact, or absent')
    if k == 'context' and not (r.get('file') or r.get('message')): out.append('needs `file` or `message`')
    if k == 'context' and r.get('file') and not (r['_root']/r['file']).is_file(): out.append(f"`file` not found: {r['_root']/r['file']}")
    if k in ('command', 'mcp', 'edit', 'stop') and r.get('action') not in ACTIONS: out.append(f"`action` must be block or note, got {r.get('action')!r}")
    if k == 'edit' and r.get('when', 'before') not in ('before', 'after'): out.append('`when` must be before or after')
    for f in REGEXES[k]:
        try:
            if r.get(f): re.compile(r[f])
        except re.error as e: out.append(f'bad regex in `{f}`: {e}')
    return out


def _code(s): return f"`{s}`" if s else ''

def trigger(r):
    "One line saying when rule `r` fires"
    k = r['_kind']
    if k == 'command': return ' '.join(filter(None, [_code(r['pattern']), r.get('unless') and f"unless {_code(r['unless'])}", r.get('cwd') and f"in {_code(r['cwd'])}"]))
    if k == 'mcp':
        cond = r.get('field') and (f"{_code(r['field'])} missing" if r.get('missing') and not r.get('match') else f"{_code(r['field'])} ~ {_code(r.get('match', ''))}")
        return ' '.join(filter(None, [_code(r['tool']), cond]))
    if k == 'edit': return ' '.join(filter(None, [r.get('when', 'before'), _code(r['path']), r.get('content') and f"with {_code(r['content'])}", r.get('exists') and 'existing files']))
    if k == 'stop': return _code(r['run'])
    if k == 'prompt': return ' '.join(filter(None, [_code(r['pattern']), r.get('harness') and 'on ' + ', '.join(r['harness'])]))
    if k == 'air': return f"{r['after']} rounds, then every {r['every']}"
    if k == 'slop': return f"worst {r['worst']} or density {r['density']}"
    if k == 'style': return f"write to {_code(r['path'])}: {_code(r['run'])}"
    return {'session-start': 'every session start'}.get(r.get('when'), f"session {r.get('when')}") if _at_start(r) else _code(r['path'])

def action(r): return dict(context='inject', prompt='note', air='note', slop='note', style='note', edit='note' if r.get('when') == 'after' else None).get(r['_kind']) or r.get('action', '')

def row(r):
    message = f"file {_code(r['file'])}" if r['_kind'] == 'context' and r.get('file') else r.get('message', '')
    return dict(id=r.get('id', ''), kind=r['_kind'], trigger=trigger(r), action=action(r), message=message, source=r.get('source', ''), file=str(r['_file']))


def _cell(s): return ' '.join(str(s).split()).replace('|', r'\|')

def markdown(rows):
    cols = 'id', 'kind', 'trigger', 'action', 'message', 'source'
    lines = ['| ' + ' | '.join(cols) + ' |', '|' + ' --- |' * len(cols)]
    return '\n'.join(lines + ['| ' + ' | '.join(_cell(r[c]) for c in cols) + ' |' for r in rows])


def splice(text, table, name):
    "`text` with the block between the rules markers replaced by `table`"
    i, j = text.find(BEGIN), text.find(END)
    if i < 0 or j < i: raise SystemExit(f'error: {name} has no {BEGIN} ... {END} block. Add both markers on their own lines, then run: ayvbrg-hook rules --write {name}')
    return text[:i + len(BEGIN)] + '\n' + table + '\n' + text[j:]


EXAMPLES = '''examples:
  ayvbrg-hook rules                          # Markdown table of every rule that applies here
  ayvbrg-hook rules --format json | jq '.[] | select(.kind == "stop")'
  ayvbrg-hook rules --check docs/hook-rules.md   # exit 1 when the table there is stale
  ayvbrg-hook rules --write docs/hook-rules.md   # rewrite the block between the markers
  ayvbrg-hook rules -C ~/ws/workspaces/task/repo              # rules as seen from another directory'''

def main(argv=None):
    ap = argparse.ArgumentParser(prog='ayvbrg-hook rules', formatter_class=argparse.RawDescriptionHelpFormatter, epilog=EXAMPLES,
                                 description=f'Print the merged rules.toml rules (nearest .agents/hooks/rules.toml first, then $XDG_CONFIG_HOME/agents/rules.toml), and keep a Markdown table of them between {BEGIN} and {END} in a doc. Exits 1 on an invalid rule.')
    ap.add_argument('--format', choices=('md', 'json'), default='md', help='output format (default: md)')
    ap.add_argument('-C', '--cwd', default='.', help='directory to read the rules from (default: current)')
    g = ap.add_mutually_exclusive_group()
    g.add_argument('--check', metavar='FILE', help="exit 1 when FILE's rules block differs from the table")
    g.add_argument('--write', metavar='FILE', help="rewrite FILE's rules block; a no-op when it is current")
    args = ap.parse_args(argv)
    try: rules = load_rules([args.cwd], args.cwd)
    except (OSError, tomllib.TOMLDecodeError) as e: raise SystemExit(f'error: cannot read rules: {e}')
    bad = [f"{r['_file']}: [[{r['_kind']}]] {r.get('id') or '(no id)'}: {p}" for r in rules for p in problems(r)]
    if bad: raise SystemExit('error: invalid rules\n' + '\n'.join(bad))
    rows = [row(r) for r in rules]
    if not (target := args.check or args.write):
        print(json.dumps(rows, indent=2) if args.format == 'json' else markdown(rows))
        return 0
    try: text = Path(target).read_text()
    except OSError as e: raise SystemExit(f'error: cannot read {target}: {e.strerror}')
    want = splice(text, markdown(rows), target)
    if want == text:
        print(f'{target}: rules table is current ({len(rows)} rules)')
        return 0
    if args.check:
        print(f'{target}: rules table is stale. Run: ayvbrg-hook rules --write {target}', file=sys.stderr)
        return 1
    Path(target).write_text(want)
    print(f'{target}: wrote {len(rows)} rules')
    return 0
