"`t3-thread list|export|brief`: read T3 Code threads from its SQLite store. The store opens read-only, so nothing here can change it."

import argparse, json, sqlite3, sys
from pathlib import Path
from urllib.parse import quote

__all__ = ['main', 'connect', 'resolve', 'threads', 'timeline', 'export', 'brief']

DB = Path.home()/'.t3/userdata/statev2.sqlite'
SKIP_ITEMS = {'reasoning', 'checkpoint'}
EDIT_TOOLS = {'Edit', 'Write', 'MultiEdit', 'NotebookEdit'}


def connect(path=None):
    db = sqlite3.connect(f'file:{quote(str(Path(path or DB).absolute()))}?mode=ro', uri=True)
    db.row_factory = sqlite3.Row
    return db


def resolve(db, ref):
    "The one thread id equal to `ref` or starting with it"
    ids = [r[0] for r in db.execute('select thread_id from orchestration_v2_projection_threads where substr(thread_id, 1, ?) = ? and deleted_at is null', (len(ref), ref))]
    if ref in ids: return ref
    if len(ids) == 1: return ids[0]
    raise SystemExit(f'no thread id starts with {ref!r}' if not ids else f'{ref!r} matches {len(ids)} threads: ' + ', '.join(ids[:10]))


def threads(db, project=None, limit=20):
    "Recent threads, newest first, optionally in projects whose id starts with `project` or whose title contains it"
    where, args = 't.deleted_at is null', []
    if project: where, args = where + " and (substr(t.project_id, 1, ?) = ? or p.title like '%' || ? || '%')", [len(project), project, project]
    return db.execute(f'''select t.thread_id, t.title, t.default_provider, t.updated_at, p.title project from orchestration_v2_projection_threads t
        left join projection_projects p on p.project_id = t.project_id where {where} order by t.updated_at desc limit ?''', [*args, limit]).fetchall()


def _thread(db, tid):
    r = db.execute('select t.*, p.title project from orchestration_v2_projection_threads t left join projection_projects p on p.project_id = t.project_id where thread_id = ?', (tid,)).fetchone()
    return dict(r) | dict(payload=json.loads(r['payload_json']))

def _runs(db, tid):
    out = {}
    for r in db.execute('select run_id, ordinal, provider, status, payload_json from orchestration_v2_projection_runs where thread_id = ?', (tid,)):
        model = (json.loads(r['payload_json']).get('modelSelection') or {}).get('model')
        out[r['run_id']] = f"Run {r['ordinal']}: {r['provider']}{f' {model}' if model else ''}, {r['status']}"
    return out


def timeline(db, tid):
    "Turn items in order, plus messages that have no turn item, as (time, kind, payload) sorted by time"
    items = [(json.loads(p), o) for p, o in db.execute('select payload_json, ordinal from orchestration_v2_projection_turn_items where thread_id = ? order by ordinal', (tid,))]
    covered = {p.get('messageId') for p, _ in items}
    out = [(p.get('startedAt') or p.get('updatedAt') or '', o, p.get('type'), p) for p, o in items if p.get('type') not in SKIP_ITEMS]
    for mid, role, created, payload in db.execute('select message_id, role, created_at, payload_json from orchestration_v2_projection_messages where thread_id = ?', (tid,)):
        if mid not in covered: out.append((created, 0, f'{role}_message', json.loads(payload)))
    return [(t, k, p) for t, _, k, p in sorted(out, key=lambda e: (e[0], e[1]))]


def _clip(s, n):
    s = s if isinstance(s, str) else json.dumps(s, ensure_ascii=False)
    return s if n is None or len(s) <= n else s[:n] + f'\n[... {len(s) - n} more characters]'

def cells(kind, p, mx):
    "Notebook-style cells, (cell type, source, output), for one timeline entry"
    if kind in ('user_message', 'assistant_message'): return [('markdown', f"### {kind.split('_')[0].title()}\n\n{p.get('text') or ''}", None)]
    if kind == 'command_execution': return [('code', p.get('input') or '', _clip(p.get('output') or '', mx))]
    if kind == 'dynamic_tool': return [('markdown', f"**Tool** `{p.get('toolName')}`\n\n```json\n{_clip(p.get('input'), mx)}\n```" + (f"\n\n```text\n{_clip(p['output'], mx)}\n```" if p.get('output') else ''), None)]
    if kind == 'file_change': return [('markdown', f"**Changed** `{p.get('fileName') or p.get('title')}`", None)]
    if kind in ('file_search', 'web_search'): return [('markdown', f"**Search** {p.get('pattern') or p.get('query') or p.get('title')}", None)]
    if kind == 'subagent': return [('markdown', f"### Subagent: {p.get('title')} ({p.get('status')})\n\nChild thread `{p.get('childThreadId')}`\n\n**Prompt**\n\n{_clip(p.get('prompt') or '', mx)}\n\n**Result**\n\n{_clip(p.get('result') or '', mx)}", None)]
    if kind == 'todo_list': return [('markdown', '**Todo list**\n\n' + '\n'.join(f"- [{'x' if s.get('status') == 'completed' else ' '}] {s.get('text')} ({s.get('status')})" for s in p.get('steps') or []), None)]
    if kind == 'notification': return [('markdown', f"> {p.get('summary') or p.get('outcome')}", None)]
    if kind == 'error': return [('markdown', f"> Error: {(p.get('failure') or {}).get('message') or p.get('title')}", None)]
    return [('markdown', f"**{kind}** {p.get('title') or ''}", None)]


def export(db, tid, fmt='md', mx=2000):
    "The thread as Markdown text or as an ipynb JSON string"
    th, runs, run, out = _thread(db, tid), _runs(db, tid), None, []
    for t, kind, p in timeline(db, tid):
        if p.get('runId') and p['runId'] != run and p['runId'] in runs:
            run = p['runId']
            out.append(('markdown', f'## {runs[run]}', None))
        out += cells(kind, p, mx)
    head = f"# {th['title']}\n\nThread `{tid}` in project {th['project']}, updated {th['updated_at']}"
    if fmt == 'md': return '\n\n'.join([head, *(f'```sh\n{s}\n```' + (f'\n\n```text\n{o}\n```' if o else '') if c == 'code' else s for c, s, o in out)]) + '\n'
    def cell(i, c, s, o):
        if c == 'markdown': return dict(cell_type='markdown', id=f'c{i}', metadata={}, source=s)
        return dict(cell_type='code', id=f'c{i}', metadata={}, execution_count=None, source=s, outputs=[dict(output_type='stream', name='stdout', text=o)] if o else [])
    nb = dict(cells=[cell(i, *c) for i, c in enumerate([('markdown', head, None), *out])], nbformat=4, nbformat_minor=5,
              metadata=dict(language_info=dict(name='bash'), t3=dict(thread_id=tid, title=th['title'], project=th['project'])))
    return json.dumps(nb, indent=1, ensure_ascii=False)


def _facts(db, tid):
    "Everything the brief can show, before it is cut to size"
    th = _thread(db, tid)
    msgs = [(r['role'], json.loads(r['payload_json'])) for r in db.execute('select role, payload_json from orchestration_v2_projection_messages where thread_id = ? order by created_at, message_id', (tid,))]
    asks = [p.get('text') or '' for role, p in msgs if role == 'user' and not (p.get('notification') or p.get('delegatedCompletion'))]
    answers = [p.get('text') or '' for role, p in msgs if role == 'assistant' and not p.get('streaming')]
    files, cmds = {}, []
    for kind, p in db.execute("select type, payload_json from orchestration_v2_projection_turn_items where thread_id = ? and type in ('file_change', 'dynamic_tool', 'command_execution') order by ordinal", (tid,)):
        p = json.loads(p)
        if kind == 'file_change' and p.get('fileName'): files[p['fileName']] = None
        elif kind == 'dynamic_tool' and p.get('toolName') in EDIT_TOOLS and isinstance(p.get('input'), dict) and p['input'].get('file_path'): files[p['input']['file_path']] = None
        elif kind == 'command_execution' and p.get('title') != 'Workspace ready' and p.get('input'): cmds.append(p['input'].strip().splitlines()[0])
    prs = {pr['url']: f"{pr['url']} ({(pr.get('snapshot') or {}).get('state', 'unknown')}): {(pr.get('snapshot') or {}).get('title', '')}" for pr in th['payload'].get('pullRequests') or []}
    for r in db.execute('select url, snapshot_json from projection_thread_pull_requests where thread_id = ?', (tid,)):
        snap = json.loads(r['snapshot_json'] or '{}')
        prs.setdefault(r['url'], f"{r['url']} ({snap.get('state', 'unknown')}): {snap.get('title', '')}")
    plan = db.execute('''select p.payload_json from orchestration_v2_projection_plans p left join orchestration_v2_projection_runs r on r.run_id = p.run_id
        where p.thread_id = ? order by coalesce(r.ordinal, 0) desc, p.rowid desc limit 1''', (tid,)).fetchone()
    todo = [f"{s.get('text')} ({s.get('status')})" for s in (json.loads(plan[0]).get('steps') or [] if plan else []) if s.get('status') != 'completed']
    subs = [f"{r['title'] or r['subagent_id']} ({r['status']}), thread {r['child_thread_id']}" for r in db.execute(
        "select json_extract(payload_json, '$.title') title, subagent_id, status, child_thread_id from orchestration_v2_projection_subagents where thread_id = ? order by started_at desc", (tid,))]
    return dict(thread=th, goal=asks[0] if asks else '', recent=asks[1:][-3:], answer=answers[-1] if answers else '',
                files=list(files)[::-1], cmds=cmds[::-1], prs=list(prs.values()), todo=todo, subs=subs)


def _render_brief(f, tid, scale):
    th, n, k = f['thread'], int(1600 * scale), max(1, int(12 * scale))
    def clip(s): return s if len(s) <= n else s[:n] + ' [...]'
    def items(xs): return '\n'.join(f'- {clip(x)}' for x in xs[:k]) + (f'\n- and {len(xs) - k} more' if len(xs) > k else '')
    where = ', '.join(x for x in (th['payload'].get('branch') and f"branch {th['payload']['branch']}", th['payload'].get('worktreePath') and f"worktree {th['payload']['worktreePath']}") if x)
    parts = [f"# Handoff: {th['title']}", f"From T3 thread `{tid}` ({th['default_provider']}, project {th['project']}, updated {th['updated_at']}){f', {where}' if where else ''}.",
             '## Goal', clip(f['goal']) or 'No user message.']
    for title, xs in (('Recent requests', f['recent']), ('Open todo items', f['todo']), ('Linked pull requests', f['prs']), ('Subagents', f['subs']), ('Files touched, latest first', f['files']), ('Commands, latest first', f['cmds'])):
        if xs: parts += [f'## {title}', items(xs)]
    if f['answer']: parts += ['## Latest assistant reply', clip(f['answer'])]
    return '\n\n'.join(parts) + '\n'


def brief(db, tid, budget=2000):
    "A deterministic handoff brief for a new thread, cut until it fits `budget` tokens at four characters per token"
    f = _facts(db, tid)
    for scale in (1, .7, .5, .35, .25, .18, .12, .08, .05):
        text = _render_brief(f, tid, scale)
        if len(text) <= budget * 4: return text
    return text[:budget * 4]


def main(argv=None):
    ap = argparse.ArgumentParser(prog='t3-thread', description=__doc__)
    ap.add_argument('--db', default=str(DB), help='T3 state database (default: %(default)s)')
    sub = ap.add_subparsers(dest='cmd', required=True)
    ls = sub.add_parser('list', help='recent threads, newest first')
    ls.add_argument('--project', help='project id prefix or title substring')
    ls.add_argument('--limit', type=int, default=20)
    ex = sub.add_parser('export', help='a thread as Markdown or a notebook')
    ex.add_argument('thread', help='thread id or unique prefix')
    ex.add_argument('--format', choices=('md', 'ipynb'), default='md')
    ex.add_argument('-o', '--output', help='file to write; stdout when omitted')
    ex.add_argument('--max-chars', type=int, default=2000, help='cut each tool input and output to this length')
    br = sub.add_parser('brief', help='a handoff brief to paste into a new thread')
    br.add_argument('thread', help='thread id or unique prefix')
    br.add_argument('--budget', type=int, default=2000, help='token budget at four characters per token')
    args = ap.parse_args(argv)
    db = connect(args.db)
    if args.cmd == 'list':
        for r in threads(db, args.project, args.limit): print('\t'.join(str(r[k] or '') for k in ('updated_at', 'default_provider', 'thread_id', 'title', 'project')))
        return 0
    tid = resolve(db, args.thread)
    text = export(db, tid, args.format, args.max_chars) if args.cmd == 'export' else brief(db, tid, args.budget)
    if args.cmd == 'export' and args.output: Path(args.output).write_text(text); print(f'{args.output}: thread {tid}', file=sys.stderr)
    else: sys.stdout.write(text)
    return 0
