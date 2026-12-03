"`ayvbrg-hook EVENT --harness HARNESS`: one hook command for Claude Code, Codex, Antigravity and Pi. It reads the runner's hook JSON on stdin and writes that runner's reply. Any error lets the call through."

import argparse, hashlib, json, os, re, shutil, subprocess, sys, tempfile, time, tomllib
from dataclasses import dataclass, field, replace
from pathlib import Path
from .slop import slop_notes

__all__ = ['main', 'prompt_notices', 'project_files']

HARNESSES = 'claude', 'codex', 'agy', 'pi'

COMPACT_MSG = "Your context was just compacted, and the summary is not the full text of anything you read before it. If ~/.agents/skills/ayvbrg-mode/worker.md was in your context, read it again now. Read again any skill whose exact text you need for the next step. Open your todo list again and continue from its first open item. The summary may tell you to resume the last task. Do that only when it records work that is still in progress. If the last user message was already answered and no task is open, reply in one line and wait for the next message."
REBUILT_MSG = "This session resumed after a compaction, so its context was rebuilt from a summary."
RESUME_MSG = "This session resumed. Your context is as it was, but the branch, the working tree and any pull request may have changed while the session was closed. Check the branch, git status and the pull request state before you act."

Q_CLAUDE = "The prompt ends with a question mark, so it is probably a question. Answer it in this turn. Claude Code hides answer text that a tool call follows, so put the answer after your last tool call. Most questions need no tool call."
Q_OTHER = "The prompt ends with a question mark, so it is probably a question. Answer it before any other work. Use a tool call only when you need one to answer accurately."
READ_MSG = "The prompt asks you to read something. Read the whole target now, before you reply. Do not answer from memory or from an earlier read."
APPROVAL_MSG = "The user approved with one word. The approval covers every item in your last proposal and the agreements made before it. It does not cover items you mentioned only in passing or earlier proposals that the user did not approve. Ask when you are unsure."
BTW_MSG = "The prompt starts with BTW, so it is a side request. Answer it first. Then continue the earlier task if it has open items. The side request does not replace or cancel that task unless the user says so."
BARE_MSGS = {
    "'": "The user sent a single apostrophe. It means your last reply ended with a caveat that may not be needed. Decide what the caveat was. If it is an obstacle that needs the user's decision, state the obstacle, its effect and the decision you need. If it is routine work, say so and do not suggest that the plan may fail. If no evidence supports it, withdraw it. Do not invent a reason for having written it.",
    '.': "The user sent a single period. It means that you should continue with your current tasks.",
    ';': "The user sent a single semicolon. It means that the user did not understand your last reply. Say it again in plain English. Use short sentences, name who does what, and define each term. Use code, symbol names and file paths in place of descriptions. Remove everything the user does not need.",
    ',': "The user sent a single comma. It means that your last reply was long and did not end with a list of what the user needs to know or answer. Send that short list now, or say that there is nothing the user needs to know or answer.",
}

STYLE_MSG = "This project has no Python formatter config, so Answer.AI's chkstyle style applies as a hint, not gospel. Change only what reads clearer:"
STYLE_MAX = 20

AIR_ROUNDS, AIR_RENUDGE, AIR_SUBSTANCE, AIR_QUOTE = 8, 5, 100, 400
AIR_MSG = "You have made {n} rounds of tool calls without writing to the user. Long runs pull your attention onto the latest results. Write a short update now. Say what the recent results showed that you did not expect. Say which part of the request your next step serves.{quote} Name the most questionable of your recent tool calls, and fix it if it was wrong. Leave this note out of your final reply."

# Hook events whose reply cannot carry context for the model; their notes wait in the pending mailbox for the next prompt.
NO_CONTEXT_EVENTS = dict(claude={'Stop', 'SubagentStop', 'MessageDisplay'}, codex={'Stop', 'SubagentStop'}, agy={'PreToolUse', 'PostToolUse', 'Stop'}, pi=set())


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
    paths: list = field(default_factory=list)
    raw: dict = field(default_factory=dict)


def edited_paths(ti):
    "Files a tool input names: `file_path`, `path`, or the Add and Update headers of an apply_patch body"
    if not isinstance(ti, dict): return []
    found = [v for k in ('file_path', 'path', 'Path', 'AbsolutePath', 'TargetFile') if isinstance(v := ti.get(k), str) and v]
    for v in ti.values():
        if isinstance(v, list): v = ' '.join(map(str, v))
        if isinstance(v, str): found += re.findall(r'^\*\*\* (?:Add|Update) File: (.+?)\s*$', v, re.M)
    return list(dict.fromkeys(found))


def view(harness, o):
    "The fields the handlers use, read from runner `harness`'s hook payload `o`"
    if harness == 'agy':
        args = (o.get('toolCall') or {}).get('args') or {}
        return Ev(harness, o.get('hookEventName', ''), o.get('cwd') or next(iter(o.get('workspacePaths') or []), ''), o.get('conversationId', ''),
                  transcript=o.get('transcriptPath') or '', command=args.get('CommandLine') or '', prompt=o.get('lastUserInput') or '', request=o.get('lastUserInput'),
                  paths=edited_paths(args), raw=o)
    if harness == 'pi':
        return Ev(harness, '', o.get('cwd', ''), o.get('session_id', ''), command=o.get('command') or '', prompt=o.get('prompt') or '',
                  source=o.get('source') or '', reply=o.get('reply'), request=o.get('request'), paths=o.get('paths') or [], raw=o)
    ti = o.get('tool_input') or {}
    cmd = (ti.get('command') or ti.get('cmd') or '') if isinstance(ti, dict) else ''
    return Ev(harness, o.get('hook_event_name', ''), o.get('cwd') or os.getcwd(), o.get('session_id', ''), transcript=o.get('transcript_path') or '',
              subagent=bool(o.get('agent_id')), command=' '.join(cmd) if isinstance(cmd, list) else cmd, prompt=o.get('prompt') or '',
              source=o.get('source') or '', reply=o.get('last_assistant_message'), paths=edited_paths(ti), raw=o)


def render(harness, name, deny=None, notes=()):
    "The stdout reply runner `harness` expects for hook event `name`"
    ctx = '\n\n'.join(notes)
    if harness == 'pi': return json.dumps(dict(deny=deny, context=ctx or None))
    if harness == 'agy':
        if name == 'PreToolUse': return json.dumps(dict(decision='deny', reason=deny) if deny else {})
        return json.dumps(dict(injectSteps=[dict(systemMessage=dict(systemMessage=ctx))]) if ctx else {})
    out = dict(permissionDecision='deny', permissionDecisionReason=deny) if deny else dict(additionalContext=ctx) if ctx else None
    return json.dumps(dict(hookSpecificOutput=dict(hookEventName=name, **out))) if out else ''


def state_dir(kind):
    "Per-kind state directory under $XDG_STATE_HOME/ayvbrg, swept of files idle for 24 hours"
    d = Path(os.environ.get('XDG_STATE_HOME') or Path.home()/'.local/state')/'ayvbrg'/kind
    d.mkdir(parents=True, exist_ok=True)
    old = time.time() - 86400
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


def project_files(cwd, name):
    "Every `.agents/hooks/<name>` from `cwd` up to the root, nearest first"
    d = Path(cwd or '.').absolute()
    return [f for p in (d, *d.parents) if (f := p/'.agents/hooks'/name).is_file()]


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


def guard(ev):
    "Deny a shell command that a `block` rule matches; add the message of each matching `note` rule"
    if not ev.command: return None, []
    user = Path(os.environ.get('XDG_CONFIG_HOME') or Path.home()/'.config')/'ayvbrg/correction-guard.toml'
    files = project_files(ev.cwd, 'correction-guard.toml') + ([user] if user.is_file() else [])
    hits = [r for f in files for r in tomllib.loads(f.read_text()).get('rule', []) if re.search(r['pattern'], ev.command)]
    def say(r): return r['message'] + (f"\nRule source: {r['source']}" if r.get('source') else '')
    block = next((say(r) for r in hits if r.get('action') == 'block'), None)
    return block, [] if block else [say(r) for r in hits if r.get('action') == 'note']


def session_start(ev):
    "Orient a session that starts, resumes or compacts, then add the project's session-start.toml text"
    kind, msgs = ev.source, []
    if kind == 'compact': msgs = [COMPACT_MSG]
    elif kind in ('resume', 'fork') and ev.harness == 'claude' and compacted_since_start(ev.transcript): kind, msgs = 'compact', [REBUILT_MSG + ' ' + COMPACT_MSG]
    elif kind in ('resume', 'fork'): kind, msgs = 'resume', [RESUME_MSG]
    else: kind = 'startup'
    extra = [t for f in project_files(ev.cwd, 'session-start.toml') if (t := tomllib.loads(f.read_text()).get(kind))]
    return None, msgs + extra


def prompt_notices(prompt, harness='claude'):
    "Notices for a question, a read request, a bare approval, a BTW side request, and the bare `'`, `.`, `;` and `,` shortcuts"
    out = []
    if prompt.rstrip().endswith('?'): out.append(Q_CLAUDE if harness == 'claude' else Q_OTHER)
    if 'please read' in prompt.lower(): out.append(READ_MSG)
    if re.sub(r'^\s+|[\s.!]+$', '', prompt.lower()) in ('go', 'ok'): out.append(APPROVAL_MSG)
    if prompt.startswith('BTW '): out.append(BTW_MSG)
    if msg := BARE_MSGS.get(prompt.strip()): out.append(msg)
    return out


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
    return None, prompt_notices(ev.prompt, ev.harness) + notes


def air(ev):
    "Count tool rounds since the user last saw a reply; nudge at AIR_ROUNDS, then every AIR_RENUDGE rounds"
    if ev.subagent: return None, []
    st = load('air', ev.session, {})
    key, text = last_said(ev, 'assistant')
    if key and key != st.get('reply') and len(text) >= AIR_SUBSTANCE: st = dict(reply=key)
    st['rounds'] = n = st.get('rounds', 0) + 1
    nudge = n >= AIR_ROUNDS and n - st.get('nudged', 0) >= AIR_RENUDGE
    if nudge: st['nudged'] = n
    save('air', ev.session, st)
    if not nudge: return None, []
    asked = ' '.join((last_said(ev, 'user')[1] or '').split())
    if len(asked) > AIR_QUOTE: asked = asked[:AIR_QUOTE - 3] + '...'
    return None, [AIR_MSG.format(n=n, quote=f' The request was "{asked}".' if asked else '')]


def slop(ev):
    "Score the final reply with slopometer and return its findings when it crosses the thresholds"
    if ev.subagent: return None, []
    text = ev.reply if ev.reply is not None else last_said(ev, 'assistant')[1]
    return None, slop_notes(text or '')


def has_formatter(path):
    "True when a ruff or black config sits between `path` and its git root"
    for d in path.parents:
        if (d/'ruff.toml').is_file() or (d/'.ruff.toml').is_file(): return True
        if (f := d/'pyproject.toml').is_file() and re.search(r'^\[tool\.(ruff|black)\b', f.read_text(errors='replace'), re.M): return True
        if (f := d/'.pre-commit-config.yaml').is_file() and re.search(r'\b(ruff|black)\b', f.read_text(errors='replace')): return True
        if (d/'.git').exists(): return False
    return False


def chkstyle(paths):
    "chkstyle's finding lines for `paths`, or [] when uvx is missing or the run fails"
    # chkstyle fixes files when project or user config sets `fix`, so it checks copies outside the project and skips a user config that fixes.
    user = Path(os.environ.get('XDG_CONFIG_HOME') or Path.home()/'.config')/'chkstyle/config.toml'
    if user.is_file() and tomllib.loads(user.read_text()).get('fix'): return []
    with tempfile.TemporaryDirectory() as tmp:
        copies = {}
        for i, p in enumerate(paths):
            (Path(tmp)/str(i)).mkdir()
            copies[str(shutil.copy(p, Path(tmp)/str(i)/p.name))] = str(p)
        try: r = subprocess.run(['uvx', '--quiet', '--from', 'fastaistyle', 'chkstyle', *copies], capture_output=True, text=True, timeout=30, cwd=tmp)
        except (OSError, subprocess.TimeoutExpired): return []
    out = []
    for line in r.stdout.splitlines():
        copy = next((c for c in copies if line.startswith(f'# {c}:')), None)
        if copy: out.append(line[2:].replace(copy, copies[copy], 1))
    return out


def style(ev):
    "Show chkstyle findings as a hint for edited Python files in a project with no formatter config"
    if ev.subagent: return None, []
    files = [p for f in ev.paths if (p := Path(ev.cwd or '.', f).absolute()).suffix == '.py' and p.is_file() and not has_formatter(p)]
    found = chkstyle(files) if files else []
    return None, [STYLE_MSG + '\n' + '\n'.join(found[:STYLE_MAX])] if found else []


EVENTS = {'guard': guard, 'session-start': session_start, 'prompt': prompt, 'air': air, 'slop': slop, 'style': style}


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

def run(event, harness, payload, raw=''):
    "The stdout reply for one hook call; notes the runner cannot show at this event wait for the next prompt"
    ev = view(harness, payload)
    seen = repeat_of(harness, event, raw)
    if seen is not False: return render(harness, ev.name, seen, [])
    deny, notes = EVENTS[event](ev)
    _seen(harness, event, raw).write_text(json.dumps(deny))
    if notes and ev.name in NO_CONTEXT_EVENTS[harness]: stash(ev.session, notes); notes = []
    return render(harness, ev.name, deny, notes)


def main(argv=None):
    ap = argparse.ArgumentParser(prog='ayvbrg-hook', description=__doc__)
    ap.add_argument('event', choices=[*EVENTS, 'wire'], help='hook event to answer, or `wire` to register the hooks in each runner')
    ap.add_argument('--harness', choices=HARNESSES, help='runner whose hook JSON is on stdin')
    ap.add_argument('--check', action='store_true', help='with `wire`: report drift and exit 1 instead of writing')
    args = ap.parse_args(argv)
    if args.event == 'wire':
        from .wire import wire
        return wire(Path(sys.argv[0]).absolute(), args.check)
    if not args.harness: ap.error('--harness is required for hook events')
    try:
        raw = sys.stdin.read()
        out = run(args.event, args.harness, json.loads(raw), raw)
    except Exception as e:
        print(f'ayvbrg-hook {args.event}: {e!r}', file=sys.stderr)
        out = '{}' if args.harness == 'agy' else ''
    if out: print(out)
    return 0
