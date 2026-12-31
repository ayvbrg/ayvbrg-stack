# /// script
# requires-python = ">=3.11"
# ///
"`typed_messages.py [ROOT]`: print the messages a person typed in ROOT's agent sessions, grouped by session, each after the end of the reply it answers. Reads T3 Code, Claude Code and Codex. Leaves out prompts that agents, schedules and hooks wrote."

import argparse, json, re, sqlite3
from datetime import datetime, timedelta, timezone
from pathlib import Path

HOME = Path.home()
T3 = HOME/'.t3/userdata'
THREADS = """select t.thread_id, t.title from orchestration_v2_projection_threads t join projection_projects p using(project_id)
where p.workspace_root = ? and t.updated_at >= ?"""
MESSAGES = """select created_at, role, json_extract(payload_json,'$.text'),
  json_extract(payload_json,'$.createdBy') = 'user' and json_extract(payload_json,'$.scheduledTaskId') is null
from orchestration_v2_projection_messages where thread_id = ? and streaming = 0 order by created_at"""


def text_of(content):
    if isinstance(content, str): return content
    return '\n'.join(b.get('text', '') for b in content or [] if isinstance(b, dict) and b.get('type') in ('text', 'input_text', 'output_text'))


def typed(text):
    "What the person typed: a slash command as `/name args`, and nothing for text a tool injected"
    if m := re.search(r'<command-name>(.*?)</command-name>', text):
        args = re.search(r'<command-args>(.*?)</command-args>', text, re.S)
        return f'{m[1]} {args[1] if args else ""}'.strip()
    text = re.sub(r'<system-reminder>.*?</system-reminder>', '', text, flags=re.S).strip()
    return '' if re.match(r'<[a-z_-]+>', text) else text


def t3(root, since):
    if not (T3/'statev2.sqlite').exists(): return
    env = (T3/'environment-id').read_text().strip()
    db = sqlite3.connect(f'file:{T3/"statev2.sqlite"}?mode=ro', uri=True)
    for tid, title in db.execute(THREADS, (str(root), since)).fetchall():
        yield title, f't3-thread://v2/{env}/{tid}', [(ts, bool(person) and role == 'user', role, text or '') for ts, role, text, person in db.execute(MESSAGES, (tid,))]


def lines(path):
    with open(path, encoding='utf-8', errors='replace') as f:
        for l in f:
            try: yield json.loads(l)
            except ValueError: pass


def inside(cwd, root): return bool(cwd) and Path(cwd).is_relative_to(root)


def claude(root, since):
    "Claude Code sessions a person ran in a terminal; T3 and SDK runs name another `entrypoint`"
    cutoff = datetime.fromisoformat(since).timestamp()
    slug = re.sub(r'[^A-Za-z0-9]', '-', str(root))
    for path in sorted((HOME/'.claude/projects').glob(f'{slug}*/*.jsonl')):
        if path.stat().st_mtime < cutoff: continue
        out = []
        for d in lines(path):
            if d.get('type') not in ('user', 'assistant') or d.get('isMeta') or d.get('isSidechain') or d.get('toolUseResult') is not None: continue
            if not inside(d.get('cwd'), root) or re.match('t3|sdk', d.get('entrypoint') or ''): break
            out.append((d.get('timestamp', ''), d['type'] == 'user', d['type'], text_of(d.get('message', {}).get('content'))))
        yield path.stem, str(path), out


def codex(root, since):
    "Codex sessions a person ran; `codex exec` and T3 runs name another originator"
    cutoff = datetime.fromisoformat(since).timestamp()
    for path in sorted((HOME/'.codex/sessions').rglob('*.jsonl')):
        if path.stat().st_mtime < cutoff: continue
        out = []
        for d in lines(path):
            p = d.get('payload') if isinstance(d.get('payload'), dict) else {}
            if d.get('type') == 'session_meta' and (not inside(p.get('cwd'), root) or re.match('t3|codex_exec', p.get('originator') or '')): break
            if d.get('type') == 'response_item' and p.get('type') == 'message' and p.get('role') in ('user', 'assistant'):
                out.append((d.get('timestamp', ''), p['role'] == 'user', p['role'], text_of(p.get('content'))))
        yield path.stem, str(path), out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('root', nargs='?', type=Path, default='.', help='project root, as T3 and the runners recorded it (default: the current folder)')
    ap.add_argument('--days', type=int, default=14, help='how far back to read (default: 14)')
    ap.add_argument('--context', type=int, default=300, help='characters of the preceding reply to show (default: 300)')
    a = ap.parse_args()
    root, since = a.root.resolve(), (datetime.now(timezone.utc) - timedelta(days=a.days)).isoformat()
    sessions = count = 0
    for title, link, msgs in (s for store in (t3, claude, codex) for s in store(root, since)):
        prev, rows = '', []
        for ts, person, role, text in msgs:
            if role == 'assistant': prev = text or prev
            elif person and ts >= since[:19] and (said := typed(text)):
                before = ' '.join(prev[-a.context:].split()) if a.context else ''
                rows.append((f'> ...{before}\n\n' if before else '') + f'[{ts[:16]}] {said}\n')
                prev = ''
        if rows:
            print(f'## {title}\n{link}\n\n' + '\n'.join(rows))
            sessions, count = sessions + 1, count + len(rows)
    print(f'{count} typed messages in {sessions} sessions since {since[:10]}')


if __name__ == '__main__': main()
