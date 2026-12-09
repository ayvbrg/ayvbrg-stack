"`ayvbrg-hook EVENT --harness HARNESS`: one hook command for Claude Code, Codex, Antigravity, Pi, and Grok. It reads the runner's hook JSON on stdin and writes that runner's reply. Any error lets the call through."

import argparse, hashlib, json, os, re, shlex, subprocess, sys, tempfile, time
from dataclasses import dataclass, field, replace
from pathlib import Path
from .slop import score, rows
from . import rules as R

__all__ = ['main', 'command_text', 'prompt_notices', 'tool_paths']


def fill(text, **kw):
    "`text` with each `{name}` replaced by `kw[name]`"
    for k, v in kw.items(): text = text.replace('{' + k + '}', str(v))
    return text

HARNESSES = 'claude', 'codex', 'agy', 'pi', 'cursor'

AIR_SUBSTANCE, AIR_QUOTE = 100, 400

# Hook events whose reply cannot carry context for the model; their notes wait in the pending mailbox for the next prompt.
NO_CONTEXT_EVENTS = dict(claude={'Stop', 'SubagentStop', 'MessageDisplay'}, codex={'Stop', 'SubagentStop'}, agy={'PreToolUse', 'PostToolUse', 'Stop'}, pi=set(),
                         cursor={'stop', 'Stop'})


@dataclass
class Ev:
    harness: str
    name: str
    cwd: str
    session: str
    transcript: str = ''
    subagent: bool = False
    command: str = ''
    prompt: str = ''
    source: str = ''
    reply: str | None = None
    request: str | None = None
    tool: str = ''
    input: dict = field(default_factory=dict)
    paths: list = field(default_factory=list)
    raw: dict = field(default_factory=dict)


def _unquote(v):
    "Antigravity can send each argument JSON-encoded a second time"
    if isinstance(v, str) and len(v) > 1 and v[0] == v[-1] == '"':
        try: return json.loads(v)
        except ValueError: pass
    return v

def tool_paths(ti):
    "Files a tool input names: `file_path`, `path`, or the Add and Update headers of an apply_patch body"
    if not isinstance(ti, dict): return []
    found = [v for k in ('file_path', 'notebook_path', 'path', 'Path', 'AbsolutePath', 'TargetFile') if isinstance(v := _unquote(ti.get(k)), str) and v]
    for v in ti.values():
        if isinstance(v, list): v = ' '.join(map(str, v))
        if isinstance(v, str): found += re.findall(r'^\*\*\* (?:Add|Update) File: (.+?)\s*$', v, re.M)
    return list(dict.fromkeys(found))


NEW_TEXT_KEYS = 'content', 'new_string', 'new_source', 'newText', 'CodeContent', 'Content', 'Replacement', 'ReplacementContent'
WRITE_TOOLS = {'Write', 'Edit', 'MultiEdit', 'NotebookEdit', 'apply_patch', 'write', 'edit', 'write_file', 'edit_file'}

def new_text(ti):
    "The text a write tool adds: whole-file content, replacement strings, or the `+` lines of a patch"
    out = []
    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k in NEW_TEXT_KEYS and isinstance(v := _unquote(v), str): out.append(v)
                else: walk(v)
        elif isinstance(o, list): [walk(v) for v in o]
        elif isinstance(o, str) and '*** Begin Patch' in o: out.extend(l[1:] for l in o.splitlines() if l.startswith('+'))
    walk(ti)
    return '\n'.join(out)

def is_write(ev): return ev.tool in WRITE_TOOLS or '*** Begin Patch' in json.dumps(ev.input)


def _normalize(o):
    "Grok field names filled into the Claude names the rest of the hook reads"
    if not isinstance(o, dict): return {}
    o = dict(o)
    for src, dst in (('hookEventName', 'hook_event_name'), ('sessionId', 'session_id'), ('toolName', 'tool_name'), ('toolInput', 'tool_input'), ('transcriptPath', 'transcript_path')):
        if not o.get(dst) and o.get(src): o[dst] = o[src]
    if not o.get('session_id'): o['session_id'] = o.get('conversation_id') or ''
    if not o.get('cwd'):
        roots = o.get('workspace_roots') or []
        if roots: o['cwd'] = roots[0]
    name = o.get('hook_event_name') or ''
    if name in ('sessionStart', 'SessionStart'): o['source'] = o.get('source') if o.get('source') in ('startup', 'resume', 'compact', 'fork') else 'startup'
    if o.get('loop_count'): o['stop_hook_active'] = True
    ti = o.get('tool_input') if isinstance(o.get('tool_input'), dict) else {}
    if not ti and o.get('command') and name in ('beforeShellExecution', 'preToolUse', 'PreToolUse'):
        ti = dict(command=o['command'])
        o['tool_input'] = ti
        o.setdefault('tool_name', 'Shell')
    if isinstance(o.get('edits'), list):
        ti = dict(ti)
        strings = [e.get('new_string') for e in o['edits'] if isinstance(e, dict) and isinstance(e.get('new_string'), str)]
        if strings: ti['new_string'] = '\n'.join(strings)
        o['tool_input'] = ti
    if isinstance(o.get('file_path'), str) and isinstance(o.get('tool_input'), dict) and 'file_path' not in o['tool_input']:
        o['tool_input'] = {**o['tool_input'], 'file_path': o['file_path']}
    return o


def view(harness, o):
    "The fields the handlers use, read from runner `harness`'s hook payload `o`"
    o = _normalize(o)
    if harness == 'agy':
        call = o.get('toolCall') or {}
        args = call.get('args') or {}
        return Ev(harness, o.get('hookEventName', ''), o.get('cwd') or next(iter(o.get('workspacePaths') or []), ''), o.get('conversationId', ''),
                  transcript=o.get('transcriptPath') or '', command=_unquote(args.get('CommandLine')) or '', prompt=o.get('lastUserInput') or '', request=o.get('lastUserInput'),
                  tool=call.get('name') or '', input=args, paths=tool_paths(args), raw=o)
    ti = o.get('tool_input') or {}
    if not isinstance(ti, dict): ti = {}
    tool = o.get('tool_name') or ''
    cmd = '' if tool.lower().startswith('mcp') else ti.get('command') or ti.get('cmd') or ''
    cmd = ' '.join(cmd) if isinstance(cmd, list) else cmd
    if harness == 'pi':
        return Ev(harness, '', o.get('cwd', ''), o.get('session_id', ''), command=cmd, prompt=o.get('prompt') or '', source=o.get('source') or '',
                  reply=o.get('reply'), request=o.get('request'), tool=tool, input=ti, paths=tool_paths(ti), raw=o)
    return Ev(harness, o.get('hook_event_name', ''), o.get('cwd') or os.getcwd(), o.get('session_id', ''), transcript=o.get('transcript_path') or '',
              subagent=bool(o.get('agent_id')), command=cmd, prompt=o.get('prompt') or '', source=o.get('source') or '', reply=o.get('last_assistant_message'),
              tool=tool, input=ti, paths=tool_paths(ti), raw=o)


def _cursor_reply(name, deny, ctx):
    "Grok's reply. The Agents Window uses camelCase events. The terminal UI uses Claude's PascalCase names and `{decision, reason}`."
    if name in ('stop', 'Stop'):
        if not deny: return ''
        return json.dumps(dict(followup_message=deny) if name == 'stop' else dict(decision='block', reason=deny))
    if name in ('preToolUse', 'beforeShellExecution', 'beforeMCPExecution', 'beforeReadFile'):
        if deny: return json.dumps(dict(permission='deny', user_message=deny, agent_message=deny))
        return json.dumps(dict(permission='allow', agent_message=ctx)) if ctx else ''
    if name == 'PreToolUse':
        return json.dumps(dict(decision='deny', reason=deny)) if deny else ''
    if name == 'beforeSubmitPrompt':
        if deny: return json.dumps({'continue': False, 'user_message': deny})
        return json.dumps({'continue': True, 'additional_context': ctx}) if ctx else ''
    if name in ('postToolUse', 'postToolUseFailure', 'sessionStart') and ctx:
        return json.dumps(dict(additional_context=ctx))
    if name in ('PostToolUse', 'SessionStart', 'UserPromptSubmit') and (deny or ctx):
        out = dict(permissionDecision='deny', permissionDecisionReason=deny) if deny else dict(additionalContext=ctx)
        return json.dumps(dict(hookSpecificOutput=dict(hookEventName=name, **out)))
    return ''


def render(harness, name, deny=None, notes=()):
    "The stdout reply runner `harness` expects for hook event `name`"
    ctx = '\n\n'.join(notes)
    if harness == 'cursor': return _cursor_reply(name, deny, ctx)
    if harness == 'pi': return json.dumps(dict(deny=deny, context=ctx or None))
    if name == 'Stop':
        if not deny: return '{}' if harness == 'agy' else ''
        return json.dumps(dict(decision='continue' if harness == 'agy' else 'block', reason=deny))
    if harness == 'agy':
        # Antigravity treats a PreToolUse reply without `decision` as a deny
        if name == 'PreToolUse': return json.dumps(dict(decision='deny', reason=deny) if deny else dict(decision='allow'))
        return json.dumps(dict(injectSteps=[dict(systemMessage=dict(systemMessage=ctx))]) if ctx else {})
    out = dict(permissionDecision='deny', permissionDecisionReason=deny) if deny else dict(additionalContext=ctx) if ctx else None
    return json.dumps(dict(hookSpecificOutput=dict(hookEventName=name, **out))) if out else ''


def state_dir(kind, keep=86400):
    "Per-kind state directory under $XDG_STATE_HOME/agents, swept of files idle for `keep` seconds"
    d = Path(os.environ.get('XDG_STATE_HOME') or Path.home()/'.local/state')/'agents'/kind
    d.mkdir(parents=True, exist_ok=True)
    old = time.time() - keep
    for f in d.iterdir():
        try:
            if f.stat().st_mtime < old: f.unlink()
        except FileNotFoundError: pass
    return d

def _state_file(kind, sid): return state_dir(kind)/(re.sub(r'[^\w.-]', '_', sid or 'none') + '.json')

def load(kind, sid, default):
    try: return json.loads(_state_file(kind, sid).read_text())
    except (OSError, ValueError): return default

def save(kind, sid, val):
    f = _state_file(kind, sid)
    tmp = f.with_suffix(f'.{os.getpid()}.tmp')
    tmp.write_text(json.dumps(val))
    tmp.replace(f)

def stash(sid, notes): save('pending', sid, load('pending', sid, []) + list(notes))

def drain(sid):
    notes = load('pending', sid, [])
    if notes: save('pending', sid, [])
    return notes


def _tail(path, size=1 << 21):
    p = Path(path or '')
    if not p.is_file(): return []
    n = p.stat().st_size
    with p.open('rb') as f:
        f.seek(max(0, n - size))
        lines = f.read().decode(errors='replace').splitlines()
    return lines[1:] if n > size else lines

def _records(path):
    for line in _tail(path):
        try: yield json.loads(line)
        except ValueError: continue

_NOT_PROMPT = ('<', 'Caveat:', '[Request interrupted', '# AGENTS.md')

def command_text(text):
    "What the user typed in a Claude Code slash-command message: its arguments and any text after the tags, else the command name; other text unchanged"
    if '<command-name>' not in text: return text
    text = re.sub(r'<assistant_citations>.*?</assistant_citations>', '', text, flags=re.S)
    tag = lambda t: m[1].strip() if (m := re.search(rf'<command-{t}>(.*?)</command-{t}>', text, re.S)) else ''
    rest = re.sub(r'<command-(message|name|args)>.*?</command-\1>', '', text, flags=re.S).strip()
    return ' '.join(filter(None, [tag('args'), rest])) or tag('name')

def chat(harness, path):
    "(role, key, text) for each user or assistant text message near the end of transcript `path`"
    for r in _records(path):
        if not isinstance(r, dict): continue
        if harness == 'agy':
            text = r.get('content') or ''
            if r.get('type') == 'USER_INPUT': yield 'user', r.get('step_index'), re.sub(r'(?s)^.*?<USER_REQUEST>\s*(.*?)\s*</USER_REQUEST>.*$', r'\1', text)
            elif r.get('type') == 'PLANNER_RESPONSE' and text: yield 'assistant', r.get('step_index'), text
            continue
        if harness == 'codex':
            p = r.get('payload') or {}
            if r.get('type') != 'response_item' or p.get('type') != 'message' or p.get('role') not in ('user', 'assistant'): continue
            role, key, blocks = p['role'], p.get('id'), p.get('content') or []
        else:
            role, key, blocks = r.get('type'), r.get('uuid'), (r.get('message') or {}).get('content')
            if role not in ('user', 'assistant') or r.get('isMeta'): continue
        text = blocks if isinstance(blocks, str) else '\n'.join(b.get('text') or '' for b in blocks or [] if isinstance(b, dict) and b.get('type') in ('text', 'input_text', 'output_text'))
        if role == 'user': text = command_text(text)
        if text.strip() and not (role == 'user' and text.lstrip().startswith(_NOT_PROMPT)): yield role, key, text


def last_said(ev, role):
    "(key, text) of the latest `role` message the runner reports for event `ev`, or (None, None)"
    if ev.harness == 'pi' or (role == 'user' and ev.harness == 'agy'):
        text = ev.reply if role == 'assistant' else ev.request
        return (hashlib.sha1(text.encode()).hexdigest() if text else None), text
    found = [(k, t) for r, k, t in chat(ev.harness, ev.transcript) if r == role]
    return found[-1] if found else (None, None)


def compacted_since_start(path):
    "True when a Claude transcript recorded a compaction after its last SessionStart hook, so this resume rebuilt a compacted context"
    p = Path(path or '')
    if not p.is_file(): return False
    boundary = start = -1
    for i, line in enumerate(p.open(errors='replace')):
        if 'compact_boundary' not in line and 'SessionStart' not in line: continue
        try: r = json.loads(line)
        except ValueError: continue
        if r.get('type') == 'system' and r.get('subtype') == 'compact_boundary': boundary = i
        if r.get('type') == 'attachment' and (r.get('attachment') or {}).get('hookEvent') == 'SessionStart': start = i
    return boundary > start


def shell_cwd(ev):
    "Where a shell command runs: the hook cwd, or the directory of a leading `cd DIR &&`"
    m = re.match(r'\s*cd\s+("[^"]+"|\'[^\']+\'|[^\s;&|]+)\s*(?:&&|;)', ev.command)
    return os.path.normpath(os.path.join(ev.cwd, os.path.expanduser(m[1].strip('\'"')))) if m else ev.cwd

def _abs(ev, paths): return [os.path.normpath(os.path.join(ev.cwd, os.path.expanduser(p))) for p in paths]

def _rules(ev, paths, cwd): return R.load_rules([*(os.path.dirname(p) for p in paths), cwd, ev.cwd], ev.cwd)


def guard(ev):
    "Before a tool runs: the first matching `block` rule of kind `command`, `mcp` or `edit` (before) denies it; otherwise each `note` and each new `context` text is added"
    paths, cwd = _abs(ev, ev.paths), shell_cwd(ev) if ev.command else ev.cwd
    rules = _rules(ev, paths, cwd)
    hits = R.command_hits(rules, ev.command, cwd) if ev.command else []
    if ev.tool: hits += R.mcp_hits(rules, ev.tool, ev.input)
    if is_write(ev): hits += R.edit_hits(rules, 'before', paths, new_text(ev.input))
    if block := next((R.say(r) for r in hits if r.get('action') == 'block'), None): return block, []
    return None, [R.say(r) for r in hits if r.get('action') == 'note'] + context(ev, rules, paths + ([cwd] if ev.command else []))


def context(ev, rules, paths):
    "Each `context` rule's text the first time this session touches one of its paths"
    seen = load('context', ev.session, [])
    hits = R.context_hits(rules, paths, set(seen))
    if hits: save('context', ev.session, seen + [R.rule_key(r) for r in hits])
    return [t for r in hits if (t := R.context_text(r))]


def session_start(ev):
    "Orient a session that starts, resumes or compacts: the text of each `context` rule whose `when` matches. A compaction also lets path `context` rules fire again, since their text left the context"
    kind = {'fork': 'resume'}.get(ev.source, ev.source) or 'startup'
    if kind == 'resume' and ev.harness == 'claude' and compacted_since_start(ev.transcript): kind = 'compact'
    if kind == 'compact': save('context', ev.session, [])
    return None, [t for r in R.start_hits(R.load_rules([ev.cwd], ev.cwd), kind) if (t := R.context_text(r))]


def prompt_notices(prompt, harness, rules):
    "The message of each `prompt` rule whose `pattern` matches `prompt` and whose `harness`, when set, names `harness`"
    return [R.say(r) for r in R.prompt_hits(rules, prompt, harness)]


def _agy_turn(ev):
    "(new user turn?, compacted since the last call?) for an Antigravity PreInvocation, which fires before every model call"
    user = checkpoint = None
    for r in _records(ev.transcript):
        if not isinstance(r, dict): continue
        if r.get('type') == 'USER_INPUT': user = r.get('step_index')
        elif r.get('type') == 'CHECKPOINT': checkpoint = r.get('step_index')
    key = user if user is not None else ev.raw.get('initialNumSteps')
    st = load('agy-turn', ev.session, {})
    new, compacted = bool(ev.prompt.strip()) and st.get('seen') != key, checkpoint is not None and st.get('checkpoint') != checkpoint
    save('agy-turn', ev.session, dict(seen=key, checkpoint=checkpoint))
    return new, compacted


def prompt(ev):
    "Prompt notices plus the notes waiting from earlier hooks; a new prompt also resets the air counter"
    notes = drain(ev.session)
    if ev.harness == 'agy':
        new, compacted = _agy_turn(ev)
        if compacted: notes = session_start(replace(ev, source='compact'))[1] + notes
        if not new: return None, notes
    save('air', ev.session, {})
    return None, prompt_notices(ev.prompt, ev.harness, R.load_rules([ev.cwd], ev.cwd)) + notes


def air(ev):
    "Count tool rounds since the user last saw a reply; the `air` rule nudges at `after` rounds, then every `every` rounds"
    r = R.first(R.load_rules([ev.cwd], ev.cwd), 'air')
    if ev.subagent or not r: return None, []
    st = load('air', ev.session, {})
    key, text = last_said(ev, 'assistant')
    if key and key != st.get('reply') and len(text) >= AIR_SUBSTANCE: st = dict(reply=key)
    st['rounds'] = n = st.get('rounds', 0) + 1
    nudge = n >= r['after'] and n - st.get('nudged', 0) >= r['every']
    if nudge: st['nudged'] = n
    save('air', ev.session, st)
    if not nudge: return None, []
    asked = ' '.join((last_said(ev, 'user')[1] or '').split())
    if len(asked) > AIR_QUOTE: asked = asked[:AIR_QUOTE - 3] + '...'
    return None, [fill(r['message'], n=n, quote=f' The request was "{asked}".' if asked else '')]


def slop_notes(r, text):
    "The `slop` rule's message when slopometer scores `text` over its `worst` or `density` limit"
    if not r or len(text.split()) < r.get('min_words', 40): return []
    res = score(text)
    if res['worst'] is None or (res['worst'] < r['worst'] and res['density'] < r['density']): return []
    return [fill(r['message'], density=res['density'], worst=res['worst'], density_limit=r['density'], worst_limit=r['worst'], rows=rows(res, r.get('top', 8)))]


def stop(ev):
    "At the end of a turn: `stop` rules whose check prints something, and the `slop` rule on the final reply. A `block` rule asks the agent to continue once per turn"
    rules = R.load_rules([ev.cwd], ev.cwd)
    hits = R.stop_hits(rules)
    blocks, notes = [R.say(r, out) for r, out in hits if r.get('action') == 'block'], [R.say(r, out) for r, out in hits if r.get('action') != 'block']
    if ev.raw.get('stop_hook_active') or ev.raw.get('continuationActive'): blocks, notes = [], blocks + notes
    if not ev.subagent: notes += slop_notes(R.first(rules, 'slop'), (ev.reply if ev.reply is not None else last_said(ev, 'assistant')[1]) or '')
    return '\n\n'.join(blocks) or None, notes


def skipped(r, path):
    "True when one of style rule `r`'s `skip` files sits between `path` and its git root, and its text matches the entry's `content` regex when one is given"
    for d in path.parents:
        for k in r.get('skip', []):
            f = d/k['file']
            if f.is_file() and (not k.get('content') or re.search(k['content'], f.read_text(errors='replace'), re.M)): return True
        if (d/'.git').exists(): return False
    return False


def check(r, paths):
    "Output lines of style rule `r`'s `run` command that match its `match` regex (group 1 when it has one), or [] when the command fails to start or times out"
    cmd = r['run'].replace('{files}', ' '.join(map(shlex.quote, map(str, paths))))
    # A neutral cwd: a mise shim for uvx fails inside a project whose mise config is untrusted
    try: out = subprocess.run(['sh', '-c', cmd], capture_output=True, text=True, timeout=r.get('timeout', 30), cwd=tempfile.gettempdir()).stdout
    except (OSError, subprocess.TimeoutExpired): return []
    found = [m for line in out.splitlines() if line.strip() and (m := re.search(r.get('match', '.+'), line))]
    return [m[1] if m.re.groups else m[0] for m in found]


def style(ev):
    "After a file write: `edit` rules with `when = \"after\"`, then each `style` rule's checker on the written files it covers, showing each finding once per session"
    paths = _abs(ev, ev.paths)
    rules = _rules(ev, paths, ev.cwd)
    notes = [R.say(r) for r in R.edit_hits(rules, 'after', paths, new_text(ev.input))] if paths else []
    if ev.subagent: return None, notes
    seen = load('style', ev.session, [])
    for r in R.of(rules, 'style'):
        files = [p for f in paths if (p := Path(f)).is_file() and R.glob_match(r['path'], f, r['_root']) and not skipped(r, p)]
        # A finding's line number shifts with each edit, so it is left out of the key
        new = [(k, line) for line in (check(r, files) if files else []) if (k := f"{R.rule_key(r)}\0{re.sub(r':[0-9]+:', ':', line, count=1)}") not in seen]
        if not new: continue
        R.fired.append(r)
        seen += [k for k, _ in new]
        notes.append(r['message'] + '\n' + '\n'.join(line for _, line in new[:r.get('max', 20)]))
    save('style', ev.session, seen)
    return None, notes


EVENTS = {'guard': guard, 'session-start': session_start, 'prompt': prompt, 'air': air, 'stop': stop, 'style': style}


def _seen(harness, event, raw): return state_dir('seen')/hashlib.sha256(f'{harness}\0{event}\0{raw}'.encode()).hexdigest()[:32]

def repeat_of(harness, event, raw):
    "The deny recorded for an identical call in the last few seconds, or False when this call is the first"
    window = float(os.environ.get('AYVBRG_DEDUPE_SECONDS', 3))
    f = _seen(harness, event, raw)
    try: fd = os.open(f, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        if time.time() - f.stat().st_mtime < window: return json.loads(f.read_text() or 'null')
        f.unlink(missing_ok=True)
        return repeat_of(harness, event, raw)
    os.close(fd)
    return False

FIRE_DAYS = 90

def log_fires(ev, event):
    "Append one line per rule whose text this call sent to `fires/<UTC date>.jsonl`, kept FIRE_DAYS days; a line names the rule and the call, never the command"
    if not R.fired: return
    now = time.gmtime()
    rows = [dict(ts=time.strftime('%Y-%m-%dT%H:%M:%SZ', now), harness=ev.harness, event=event, session=ev.session, cwd=ev.cwd,
                 rule=R.rule_key(r), kind=r['_kind'], action=R.action(r), file=str(r['_file'])) for r in R.fired]
    try:
        with (state_dir('fires', FIRE_DAYS * 86400)/time.strftime('%Y-%m-%d.jsonl', now)).open('a') as f: f.write(''.join(json.dumps(row) + '\n' for row in rows))
    except OSError as e: print(f'ayvbrg-hook fire log: {e!r}', file=sys.stderr)

def run(event, harness, payload):
    "The stdout reply for one hook call; notes the runner cannot show at this event wait for the next prompt"
    ev = view(harness, payload)
    # Keyed on the parsed payload: the project wrapper's `$(cat)` drops the trailing newline the global call still has
    key = json.dumps(payload, sort_keys=True)
    seen = repeat_of(harness, event, key)
    if seen is not False: return render(harness, ev.name, seen, [])
    deny, notes = EVENTS[event](ev)
    log_fires(ev, event)
    _seen(harness, event, key).write_text(json.dumps(deny))
    if notes and ev.name in NO_CONTEXT_EVENTS[harness]: stash(ev.session, notes); notes = []
    return render(harness, ev.name, deny, notes)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] == ['rules']: return R.main(argv[1:])
    ap = argparse.ArgumentParser(prog='ayvbrg-hook', description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter,
                                 epilog='examples:\n  ayvbrg-hook rules --help\n  ayvbrg-hook wire --check\n  echo \'{"tool_name":"Bash","tool_input":{"command":"ls"}}\' | ayvbrg-hook guard --harness claude')
    ap.add_argument('event', choices=[*EVENTS, 'wire', 'rules'], help='hook event to answer, `wire` to register the hooks in each runner, or `rules` to print the rules')
    ap.add_argument('--harness', choices=HARNESSES, help='runner whose hook JSON is on stdin')
    ap.add_argument('--check', action='store_true', help='with `wire`: report drift and exit 1 instead of writing')
    args = ap.parse_args(argv)
    if args.event == 'wire':
        from .wire import wire
        return wire(Path(sys.argv[0]).absolute(), args.check)
    if not args.harness: ap.error('--harness is required for hook events')
    try: out = run(args.event, args.harness, json.loads(sys.stdin.read()))
    except Exception as e:
        print(f'ayvbrg-hook {args.event}: {e!r}', file=sys.stderr)
        out = (json.dumps(dict(decision='allow')) if args.event == 'guard' else '{}') if args.harness == 'agy' else ''
    if out: print(out)
    return 0
