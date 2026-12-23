"`ayws`: keep a multi-repo workspace's anchor clones current, and create, inspect and remove task worktrees under `workspaces/<task>/<repo>`."

import argparse, json, os, random, re, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path

__all__ = ['main', 'Fail', 'Repo', 'find_root', 'listed', 'read_env']

SLUG = re.compile(r'[\w.-]+/[\w.-]+')
NAME = re.compile(r'[a-z0-9]+(-[a-z0-9]+)*')
SHA = re.compile(r'[0-9a-f]{40}|[0-9a-f]{64}')
ADJECTIVES = 'swift bright clever smooth quick clean sharp neat cool fast'.split()
NOUNS = 'fix task work dev patch branch code build test run'.split()
ENV_GLOBS = '.env', '.env.*', '**/.env', '**/.env.*', ':(glob,exclude)**/node_modules/**', ':(glob,exclude)**/.venv/**'
ENV_TEMPLATE = re.compile(r'\.env(\..*)?\.(example|sample|template).*|\.env(\..*)?\.dist')


class Fail(Exception): "A one-line, actionable error; `ayws` prints it and exits 1"


def sh(*cmd, cwd=None, check=True):
    "stdout of `cmd`, stripped; raises `Fail` with the last stderr line when `check` and it exits non-zero"
    try: r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    except FileNotFoundError: raise Fail(f'{cmd[0]} is not on PATH')
    if check and r.returncode:
        why = (r.stderr or r.stdout).strip().splitlines()
        raise Fail(f"`{' '.join(map(str, cmd))}` failed: {why[-1] if why else f'exit {r.returncode}'}")
    return r.stdout.strip()

def git(repo, *args, check=True): return sh('git', '-C', str(repo), *args, check=check)

def git_ok(repo, *args): return subprocess.run(['git', '-C', str(repo), *args], capture_output=True).returncode == 0


@dataclass
class Repo:
    slug: str
    path: Path
    @property
    def name(self): return self.path.name


def find_root(start=None):
    "The nearest directory at or above `start` that holds `repos.txt`"
    d = Path(start or os.getcwd()).absolute()
    for p in (d, *d.parents):
        if (p/'repos.txt').is_file(): return p
    raise Fail(f'no repos.txt in {d} or above; run inside a workspace or pass --root DIR')


def listed(root):
    "The repos `repos.txt` and `repos-local.txt` list, one `owner/name [path]` per line"
    out = {}
    for f in (root/'repos.txt', root/'repos-local.txt'):
        if not f.is_file(): continue
        for n, line in enumerate(f.read_text().splitlines(), 1):
            if not (parts := line.split('#', 1)[0].split()): continue
            if not SLUG.fullmatch(parts[0]) or len(parts) > 2: raise Fail(f'{f}:{n}: expected `owner/name [path]`, got {line.strip()!r}')
            out[parts[0]] = Repo(parts[0], root/(parts[1] if len(parts) > 1 else 'repos/' + parts[0].split('/')[1]))
    return list(out.values())


def resolve(root, key):
    "The listed repo named `key` (`name` or `owner/name`), else an unlisted anchor at `repos/<key>`"
    hits = [r for r in listed(root) if key in (r.slug, r.name)]
    if len(hits) > 1: raise Fail(f"{key} names {', '.join(r.slug for r in hits)}; pass owner/name")
    if hits: return hits[0]
    if NAME.fullmatch(key) and (root/'repos'/key/'.git').exists(): return Repo('', root/'repos'/key)
    raise Fail(f'{key} is not in repos.txt; add it with: ayws add OWNER/{key}')


def anchor_of(path):
    "The primary checkout that owns worktree `path`"
    common = git(path, 'rev-parse', '--path-format=absolute', '--git-common-dir')
    return Path(common).parent


def clone(repo):
    url = os.environ.get('AYWS_GIT_URL', 'git@github.com:{slug}.git').format(slug=repo.slug)
    repo.path.parent.mkdir(parents=True, exist_ok=True)
    sh('git', 'clone', '--quiet', url, str(repo.path))


def default_branch(path):
    if not git_ok(path, 'symbolic-ref', '-q', 'refs/remotes/origin/HEAD'): git(path, 'remote', 'set-head', 'origin', '--auto', check=False)
    return git(path, 'symbolic-ref', '--short', 'refs/remotes/origin/HEAD', check=False).removeprefix('origin/') or 'main'


def check_anchor(repo):
    "Fail unless `repo` is a real primary checkout"
    p = repo.path
    if not p.is_dir() or p.is_symlink(): raise Fail(f'anchor clone not found: {p}; run: ayws sync')
    if Path(git(p, 'rev-parse', '--show-toplevel')) != p.resolve() or anchor_of(p) != p.resolve(): raise Fail(f'{p} must be a primary checkout, not a linked worktree')


def update_anchor(repo):
    "Fast-forward a clean, attached anchor to its origin upstream; returns the upstream ref"
    p, n = repo.path, repo.name
    if git(p, 'status', '--porcelain'): raise Fail(f'{n}: anchor {p} has local changes; commit, stash or move them to a task worktree first')
    if not git_ok(p, 'symbolic-ref', '-q', 'HEAD'): raise Fail(f'{n}: anchor is detached; reattach it with: git -C {p} switch <default branch>')
    up = git(p, 'rev-parse', '--symbolic-full-name', '@{upstream}', check=False)
    if not up.startswith('refs/remotes/origin/'): raise Fail(f'{n}: anchor branch does not track origin; fix it with: git -C {p} branch -u origin/<branch>')
    git(p, 'fetch', '--quiet', '--prune', 'origin')
    if git(p, 'rev-list', '--count', f'{up}..HEAD') != '0': raise Fail(f'{n}: anchor branch is ahead of or diverged from {up}; it was left unchanged')
    git(p, 'pull', '--quiet', '--ff-only')
    if git(p, 'rev-parse', 'HEAD') != git(p, 'rev-parse', up): raise Fail(f'{n}: anchor is not up to date with {up}')
    return up.removeprefix('refs/remotes/')


def fetch_origin(repo):
    "Fetch origin without touching a live workspace root checkout; returns the origin/<branch> base ref"
    p, n = repo.path, repo.name
    git(p, 'fetch', '--quiet', '--prune', 'origin')
    up = git(p, 'rev-parse', '--symbolic-full-name', '@{upstream}', check=False)
    if not up.startswith('refs/remotes/origin/'): up = f'refs/remotes/origin/{default_branch(p)}'
    if not git_ok(p, 'rev-parse', '--verify', '--quiet', f'{up}^{{commit}}'): raise Fail(f'{n}: origin ref not found: {up}')
    return up.removeprefix('refs/remotes/')


def plan_links(repo, envs=(), extras=(), root=None):
    "Ignored, untracked files of anchor `repo` to symlink into a new worktree: env files, `.claude/settings.local.json`, then `extras`"
    p, links = repo.path, []
    def add(rel):
        if rel.startswith(('/', '-')) or '\n' in rel or any(s in ('', '.', '..') for s in rel.split('/')): raise Fail(f'link paths must be plain relative file paths: {rel!r}')
        if not (p/rel).is_file(): raise Fail(f'{repo.name}: link source is missing or not a file: {rel}')
        if git_ok(p, 'ls-files', '--error-unmatch', '--', rel): raise Fail(f'{repo.name}: cannot link a tracked file: {rel}')
        if not git_ok(p, 'check-ignore', '-q', '--', rel): raise Fail(f'{repo.name}: link source is not ignored: {rel}')
        if rel not in links: links.append(rel)
    if envs:
        for rel in envs:
            if not re.fullmatch(r'\.env(\..+)?', rel.rsplit('/', 1)[-1]): raise Fail(f'--env expects a .env or .env.* file, got {rel}')
            add(rel)
    else:
        globs = ENV_GLOBS + ((':(glob,exclude)repos/**', ':(glob,exclude)workspaces/**') if root and p.resolve() == root.resolve() else ())
        found = git(p, 'ls-files', '--others', '--ignored', '--exclude-standard', '-z', '--', *globs)
        for rel in filter(None, found.split('\0')):
            if not ENV_TEMPLATE.fullmatch(rel.rsplit('/', 1)[-1]) and (p/rel).is_file(): add(rel)
    if (p/'.claude/settings.local.json').is_file() and git_ok(p, 'check-ignore', '-q', '.claude/settings.local.json'): add('.claude/settings.local.json')
    for rel in extras: add(rel)
    return links


def link_into(repo, wt, links):
    "Symlink each planned file into worktree `wt`, after checking every destination first"
    for rel in links:
        dest = wt/rel
        if dest.exists() or dest.is_symlink(): raise Fail(f'{rel} already exists in {wt}; it was kept and nothing was linked')
        for parent in Path(rel).parents:
            if parent != Path('.') and (wt/parent).is_symlink(): raise Fail(f'{parent} is a symlink in {wt}; refusing to link {rel} through it')
        if not git_ok(wt, 'check-ignore', '-q', '--', rel): raise Fail(f'{rel} is not ignored on the new branch; it was not linked')
    for rel in links:
        (wt/rel).parent.mkdir(parents=True, exist_ok=True)
        (wt/rel).symlink_to(repo.path/rel)


def allocate_task(root, task=None):
    "(task name, whether this call created its directory); a generated name is adjective-noun-HHMM"
    ws = root/'workspaces'
    if ws.is_symlink(): raise Fail(f'{ws} must not be a symlink')
    ws.mkdir(exist_ok=True)
    if task:
        if not NAME.fullmatch(task): raise Fail(f'task names use lowercase words and digits joined by hyphens, got {task!r}')
        d = ws/task
        if d.is_symlink(): raise Fail(f'{d} must not be a symlink')
        if d.exists():
            if not d.is_dir(): raise Fail(f'{d} is not a directory')
            return task, False
        d.mkdir()
        return task, True
    start, hhmm = random.randrange(100), time.strftime('%H%M')
    for i in range(100):
        pair = (start + i) % 100
        name = f'{ADJECTIVES[pair // 10]}-{NOUNS[pair % 10]}-{hhmm}'
        try: (ws/name).mkdir()
        except FileExistsError: continue
        return name, True
    raise Fail('every generated task name for this minute is taken; pass --task NAME')


def add_worktree(repo, wt, base=None, branch=None, existing=None):
    "Create worktree `wt`: an existing local or `origin/` branch, else a new untracked branch from `base`; returns the branch"
    p = repo.path
    if existing and existing.startswith('origin/'):
        b = existing.removeprefix('origin/')
        sh('git', 'check-ref-format', '--branch', b)
        git(p, 'fetch', '--quiet', 'origin', f'+refs/heads/{b}:refs/remotes/origin/{b}')
        if git_ok(p, 'show-ref', '--verify', '--quiet', f'refs/heads/{b}'): git(p, 'worktree', 'add', '--quiet', str(wt), b)
        else: git(p, 'worktree', 'add', '--quiet', '--track', '-b', b, str(wt), f'origin/{b}')
        return b
    if existing:
        sh('git', 'check-ref-format', '--branch', existing)
        if not git_ok(p, 'show-ref', '--verify', '--quiet', f'refs/heads/{existing}'): raise Fail(f'{repo.name}: local branch not found: {existing}; for a remote branch pass origin/{existing}')
        git(p, 'worktree', 'add', '--quiet', str(wt), existing)
        return existing
    sh('git', 'check-ref-format', '--branch', branch)
    git(p, 'rev-parse', '--verify', '--quiet', '--end-of-options', f'{base}^{{commit}}')
    git(p, 'worktree', 'add', '--quiet', '--no-track', '-b', branch, str(wt), base)
    return branch


def add_review(repo, wt, task, ref, head, base):
    "Create a detached worktree at `head` after fetching `ref` and checking it still points there"
    p, tmp = repo.path, f'refs/worktree-setup/{task}/{repo.name}/{os.getpid()}'
    if git_ok(p, 'show-ref', '--verify', '--quiet', tmp): raise Fail(f'review ref already in use: {tmp}')
    try:
        git(p, 'fetch', '--quiet', '--no-write-fetch-head', 'origin', f'{ref}:{tmp}')
        if git(p, 'rev-parse', tmp) != head: raise Fail(f'{ref} no longer points at {head}; the PR moved, so run ayws review again')
        if not git_ok(p, 'cat-file', '-e', f'{base}^{{commit}}'): git(p, 'fetch', '--quiet', '--no-write-fetch-head', 'origin', base)
        git(p, 'cat-file', '-e', f'{base}^{{commit}}')
        git(p, 'worktree', 'add', '--quiet', '--detach', str(wt), head)
        if git(wt, 'rev-parse', 'HEAD') != head: raise Fail(f'{wt} HEAD is not {head}')
    finally: git(p, 'update-ref', '-d', tmp, check=False)


def make_task(root, repos, task, build):
    "Run `build(repo, worktree)` for each repo inside one task directory; a failure keeps what it created and names it"
    for r in repos:
        if task and ((wt := root/'workspaces'/task/r.name).exists() or wt.is_symlink()): raise Fail(f'{wt} already exists; pick another --task or remove it with: ayws rm {task} {r.name}')
    task, created = allocate_task(root, task)
    done = []
    try:
        for r in repos:
            wt = root/'workspaces'/task/r.name
            try: done.append(dict(repo=r.name, path=str(wt), **build(r, wt)))
            except Fail as e:
                if wt.exists(): raise Fail(f'{e}\nworktree kept for inspection: {wt}')
                raise
    except Fail as e:
        if done: raise Fail(f"{e}\nalready created: {', '.join(d['path'] for d in done)}")
        raise
    finally:
        if created and not any((root/'workspaces'/task).iterdir()): (root/'workspaces'/task).rmdir()
    return dict(task=task, worktrees=done)


def new_text(res):
    lines = [f"task: {res['task']}"]
    for w in res['worktrees']:
        lines += [f"{w['repo']}: {w['path']}", f"  {'detached at ' + w['head'] if w.get('head') else 'branch ' + w['branch']}"] + [f'  linked {l}' for l in w['links']]
    return '\n'.join(lines + [f"cd {res['worktrees'][0]['path']}"] if res['worktrees'] else lines)


def cmd_new(a, root):
    if a.existing_branch and (a.branch or a.base): raise Fail('--existing-branch cannot be combined with --branch or --base')
    repos = [resolve(root, k) for k in a.repos]
    plans = {}
    for r in repos:
        check_anchor(r)
        up = fetch_origin(r) if r.path.resolve() == root.resolve() else update_anchor(r)
        plans[r.name] = up, plan_links(r, a.env, a.link, root)
    def build(r, wt):
        up, links = plans[r.name]
        b = add_worktree(r, wt, base=a.base or up, branch=a.branch or f'sess/{wt.parent.name}', existing=a.existing_branch)
        link_into(r, wt, links)
        return dict(branch=b, links=links)
    return make_task(root, repos, a.task, build), new_text


PR_URL = re.compile(r'https?://github\.com/([\w.-]+/[\w.-]+)/pull/(\d+)\b.*')

def repo_here(root):
    "The listed repo whose anchor owns the current directory, or None"
    try: anchor = anchor_of(os.getcwd())
    except Fail: return None
    return next((r for r in listed(root) if r.path.resolve() == anchor), None)


def cmd_review(a, root):
    if m := PR_URL.fullmatch(a.pr): slug, number = m[1], m[2]
    elif a.pr.isdigit():
        r = resolve(root, a.repo) if a.repo else repo_here(root)
        if not r: raise Fail(f'cannot tell which repo PR {a.pr} belongs to; run: ayws review {a.pr} --repo NAME')
        slug, number = r.slug, a.pr
    else: raise Fail(f'expected a PR URL or number, got {a.pr!r}; e.g. ayws review https://github.com/OWNER/NAME/pull/12')
    repo = resolve(root, slug if any(r.slug == slug for r in listed(root)) else slug.split('/')[1])
    if not repo.slug: repo.slug = slug
    check_anchor(repo)
    try: pr = json.loads(sh('gh', 'pr', 'view', number, '-R', slug, '--json', 'number,url,headRefOid,baseRefOid'))
    except ValueError: raise Fail(f'gh returned no JSON for {slug}#{number}')
    head, base = pr.get('headRefOid', ''), pr.get('baseRefOid', '')
    if not (SHA.fullmatch(head) and SHA.fullmatch(base)): raise Fail(f'gh did not report full head and base SHAs for {slug}#{number}')
    if a.head and a.head != head: raise Fail(f'{slug}#{number} head is {head}, not the recorded {a.head}; refresh the recorded head')
    task = a.task or next(t for k in range(1, 1000) if not (root/'workspaces'/(t := f'{repo.name}-{number}-r{k}')).exists())
    links = plan_links(repo, root=root)
    def build(r, wt):
        add_review(r, wt, task, f'refs/pull/{number}/head', head, base)
        link_into(r, wt, links)
        return dict(head=head, base=base, pr=pr.get('url', ''), links=links)
    return make_task(root, [repo], task, build), new_text


GITHUB = re.compile(r'github\.com[:/]([\w.-]+/[\w.-]+?)(?:\.git)?/?$')

def remote_state(repos):
    "{path: (moved, merged_pr)} from one batched GitHub query on each checkout's current branch; {} when gh or the query fails, so every repo gets pulled"
    parts, keys = [], {}
    for i, r in enumerate(repos):
        b = git(r.path, 'branch', '--show-current', check=False)
        m = GITHUB.search(git(r.path, 'remote', 'get-url', 'origin', check=False))
        if not (b and m): continue
        owner, name = m.group(1).split('/')
        q = json.dumps
        parts.append(f'r{i}: repository(owner: {q(owner)}, name: {q(name)}) {{ defaultBranchRef {{ name }} ref(qualifiedName: {q("refs/heads/" + b)}) {{ target {{ oid }} }} '
                     f'pullRequests(headRefName: {q(b)}, states: [MERGED], last: 1) {{ nodes {{ number baseRefName }} }} }}')
        keys[f'r{i}'] = r, b
    if not parts: return {}
    try: data = json.loads(sh('gh', 'api', 'graphql', '-f', f"query={{ {' '.join(parts)} }}"))['data']
    except (Fail, ValueError, KeyError, TypeError): return {}
    out = {}
    for k, (r, b) in keys.items():
        d = data.get(k) or {}
        oid = ((d.get('ref') or {}).get('target') or {}).get('oid')
        nodes = (d.get('pullRequests') or {}).get('nodes') or []
        merged = nodes[0] if nodes and b != (d.get('defaultBranchRef') or {}).get('name') else None
        local = git(r.path, 'rev-parse', f'origin/{b}', check=False)
        out[r.path] = (oid != local) and not (merged and oid is None), merged
    return out


def adopt_unlisted(root, repos):
    "Append checkouts under repos/ that no list names to repos-local.txt; returns the lines added. Nothing is ever deleted"
    known, added = {r.path.resolve() for r in repos if r.path.resolve() != root.resolve()}, []
    for d in sorted((root/'repos').glob('*')) + sorted((root/'repos').glob('*/*')):
        if not (d/'.git').exists() or d.resolve() in known or any(d.resolve().is_relative_to(k) for k in known): continue
        if not (m := GITHUB.search(git(d, 'remote', 'get-url', 'origin', check=False))): continue
        rel = str(d.relative_to(root))
        added.append(m.group(1) + ('' if rel == f"repos/{m.group(1).split('/')[1]}" else f' {rel}'))
        known.add(d.resolve())
    if added:
        f = root/'repos-local.txt'
        old = f.read_text() if f.is_file() else ''
        f.write_text(old + ('\n' if old and not old.endswith('\n') else '') + '\n'.join(added) + '\n')
    return added


def pull(r):
    try: return dict(pulled=True, out=git(r.path, 'pull', '--quiet', '--stat'))
    except Fail as e: return dict(error=str(e))


def cmd_sync(a, root):
    if git_ok(root, 'rev-parse', '--abbrev-ref', '@{upstream}'):
        try: git(root, 'pull', '--quiet')
        except Fail as e: raise Fail(f'pulling the workspace repo failed, so nothing else was synced: {e}')
    repos, rows = [r for r in listed(root) if r.path.resolve() != root.resolve()], {}
    for r in repos:
        rows[r.path] = dict(repo=r.slug, path=str(r.path.relative_to(root)))
        if (r.path/'.git').exists(): continue
        try: clone(r); rows[r.path]['cloned'] = True
        except Fail as e: rows[r.path]['error'] = str(e)
    have = [r for r in repos if not rows[r.path].keys() & {'cloned', 'error'}]
    state = remote_state(have)
    todo = [r for r in have if state.get(r.path, (True, None))[0]]
    with ThreadPoolExecutor(8) as ex:
        for r, res in zip(todo, ex.map(pull, todo)): rows[r.path].update(res)
    for r in have:
        if (pr := state.get(r.path, (True, None))[1]): rows[r.path]['merged_pr'] = dict(number=pr['number'], base=pr['baseRefName'], branch=git(r.path, 'branch', '--show-current'))
    added = adopt_unlisted(root, repos)
    hooks = (root/'.githooks').is_dir() and git_ok(root, 'rev-parse', '--git-dir')
    if hooks: git(root, 'config', 'core.hooksPath', '.githooks')
    res = dict(ok=not any('error' in r for r in rows.values()), repos=list(rows.values()), added_local=added, hooks_path='.githooks' if hooks else None)
    def line(r):
        if 'error' in r: return f"✗ {r['path']}: {r['error']}"
        state = 'cloned' if r.get('cloned') else 'pulled' if r.get('pulled') else 'up to date'
        warn = f" (on '{r['merged_pr']['branch']}', PR #{r['merged_pr']['number']} merged into {r['merged_pr']['base']})" if r.get('merged_pr') else ''
        return f"✓ {r['path']}: {state}{warn}"
    def text(res):
        out = [line(r) for r in res['repos']] + [f'added to repos-local.txt: {l}' for l in res['added_local']]
        return '\n'.join(out + (['core.hooksPath = .githooks'] if res['hooks_path'] else []))
    return res, text


def cmd_add(a, root):
    if not SLUG.fullmatch(a.slug): raise Fail(f'expected OWNER/NAME, got {a.slug!r}; e.g. ayws add acme/api')
    f = root/('repos-local.txt' if a.local else 'repos.txt')
    known = next((r for r in listed(root) if r.slug == a.slug), None)
    if not known:
        old = f.read_text() if f.is_file() else ''
        f.write_text(old + ('\n' if old and not old.endswith('\n') else '') + ' '.join(filter(None, [a.slug, a.path])) + '\n')
    repo = next(r for r in listed(root) if r.slug == a.slug)
    cloned = not (repo.path/'.git').exists()
    if cloned: clone(repo)
    res = dict(repo=a.slug, path=str(repo.path.relative_to(root)), file=None if known else f.name, cloned=cloned)
    return res, lambda r: f"{r['repo']}: {'listed in ' + r['file'] if r['file'] else 'already listed'}, {'cloned into' if r['cloned'] else 'already cloned at'} {r['path']}"


def worktrees(anchor):
    "Linked worktree paths of `anchor`, without the primary checkout"
    paths = [l[9:] for l in git(anchor, 'worktree', 'list', '--porcelain').splitlines() if l.startswith('worktree ')]
    return [Path(p) for p in paths[1:]]


def pr_states(slug_or_dir):
    "{branch: (number, state)} for up to 1000 PRs, newest first; {} when gh is missing or fails"
    args = ['-R', slug_or_dir] if isinstance(slug_or_dir, str) else []
    try: prs = json.loads(sh('gh', 'pr', 'list', *args, '--state', 'all', '--limit', '1000', '--json', 'number,state,headRefName', cwd=None if args else slug_or_dir) or '[]')
    except (Fail, ValueError): return {}
    out = {}
    for p in prs: out.setdefault(p['headRefName'], (p['number'], p['state']))
    return out


def task_dirs(root, task=None):
    ws = root/'workspaces'
    if task:
        if not (ws/task).is_dir(): raise Fail(f'no task {task} in {ws}; list tasks with: ayws status')
        return [ws/task]
    return sorted(d for d in ws.iterdir() if d.is_dir()) if ws.is_dir() else []


def cmd_status(a, root):
    slugs, prs, rows = {r.path.resolve(): r.slug for r in listed(root)}, {}, []
    for d in task_dirs(root, a.task):
        for wt in sorted(p for p in d.iterdir() if (p/'.git').is_file()):
            branch = git(wt, 'symbolic-ref', '-q', '--short', 'HEAD', check=False)
            up = git(wt, 'rev-parse', '--abbrev-ref', '@{upstream}', check=False) or (f'origin/{branch}' if branch and git_ok(wt, 'rev-parse', '-q', '--verify', f'origin/{branch}') else '')
            behind, ahead = map(int, git(wt, 'rev-list', '--left-right', '--count', f'{up}...HEAD').split()) if up else (None, None)
            slug = slugs.get(anchor_of(wt))
            if slug and slug not in prs: prs[slug] = pr_states(slug)
            pr = prs.get(slug, {}).get(branch) if branch else None
            rows.append(dict(task=d.name, repo=wt.name, path=str(wt), branch=branch or None, dirty=len(git(wt, 'status', '--porcelain').splitlines()),
                             upstream=up or None, ahead=ahead, behind=behind, pr=pr and pr[0], pr_state=pr and pr[1], merged=bool(pr and pr[1] == 'MERGED')))
    def text(rows):
        if not rows: return 'no task worktrees'
        out = ['TASK\tREPO\tBRANCH\tDIRTY\tAHEAD\tBEHIND\tPR\tNOTE']
        for r in rows:
            pr = f"#{r['pr']} {r['pr_state']}" if r['pr'] else '-'
            note = f"merged; remove with: ayws rm {r['task']} {r['repo']}" if r['merged'] else ''
            out.append('\t'.join(map(str, [r['task'], r['repo'], r['branch'] or '(detached)', r['dirty'], '-' if r['ahead'] is None else r['ahead'], '-' if r['behind'] is None else r['behind'], pr, note])))
        return '\n'.join(out)
    return rows, text


def merge_base_ref(anchor, base):
    "The ref the MERGED column checks against, fetched when it is an origin ref"
    if not base:
        for cand in (git(anchor, 'symbolic-ref', '-q', '--short', 'refs/remotes/origin/HEAD', check=False), 'origin/main', 'origin/master'):
            if cand and git_ok(anchor, 'rev-parse', '--verify', '--quiet', f'{cand}^{{commit}}'):
                base = cand
                break
        else: raise Fail(f'{anchor}: no base ref (origin/HEAD, origin/main and origin/master are all missing); pass --base REF')
    if base.startswith('origin/') and not git_ok(anchor, 'fetch', '--quiet', 'origin', f"+refs/heads/{base.removeprefix('origin/')}:refs/remotes/{base}"):
        print(f'warning: could not fetch {base}; MERGED may be stale', file=sys.stderr)
    if not git_ok(anchor, 'rev-parse', '--verify', '--quiet', f'{base}^{{commit}}'): raise Fail(f'{anchor}: base ref not found: {base}')
    return base


def last_chat(wt, transcripts):
    "mtime of the newest transcript under `transcripts` that names a path inside `wt`, or None"
    pats = [f'{wt}/', f'{wt}"']
    cmd = ['rg', '-l', '-F', *sum((['-e', p] for p in pats), []), str(transcripts)] if shutil.which('rg') else ['grep', '-rlF', *sum((['-e', p] for p in pats), []), str(transcripts)]
    files = subprocess.run(cmd, capture_output=True, text=True).stdout.splitlines()
    return max((os.path.getmtime(f) for f in files), default=None)


def human(kb):
    for unit in 'KMGT':
        if kb < 1024 or unit == 'T': return f'{kb:.0f}{unit}' if unit == 'K' else f'{kb:.1f}{unit}'
        kb /= 1024


def bucket(dirty, pr, merged, checked, recent):
    if dirty.startswith('wip'): return 'hold-wip'
    if pr and 'OPEN' in pr: return 'hold-open-pr'
    if not checked: return 'review-history'
    if recent: return 'verify-recent-chat'
    return 'safe' if merged or pr else 'review'


def audit_row(wt, base, prs, transcripts, now):
    head = git(wt, 'rev-parse', 'HEAD', check=False)
    ts = int(git(wt, 'log', '-1', '--format=%ct', 'HEAD', check=False) or 0)
    merged = bool(head) and git_ok(wt, 'merge-base', '--is-ancestor', head, base)
    status = git(wt, 'status', '--porcelain', check=False).splitlines()
    tracked = [l for l in status if not l.startswith('??')]
    dirty = f'wip:{len(tracked)}' if tracked else f'scratch:{len(status)}' if status else 'clean'
    branch = git(wt, 'symbolic-ref', '-q', '--short', 'HEAD', check=False)
    if not branch: remote = 'detached'
    elif git_ok(wt, 'show-ref', '--verify', '--quiet', f'refs/remotes/origin/{branch}'):
        remote = 'pushed' if git(wt, 'rev-parse', f'origin/{branch}') == head else 'ahead' + git(wt, 'rev-list', '--count', f'origin/{branch}..HEAD')
    else: remote = 'no-remote'
    pr = f'#{prs[branch][0]}/{prs[branch][1]}' if branch in prs else None
    checked = bool(transcripts) and Path(transcripts).is_dir()
    chat = last_chat(wt, transcripts) if checked else None
    kb = int((subprocess.run(['du', '-sk', str(wt)], capture_output=True, text=True).stdout.split() or ['0'])[0])
    recent = bool(chat and now - chat <= 4 * 86400)
    return dict(worktree=str(wt), size_kb=kb, size=human(kb), age_days=(now - ts) // 86400 if ts else None, merged=merged, dirty=dirty, remote=remote, pr=pr,
                last_chat=time.strftime('%Y-%m-%d', time.localtime(chat)) if chat else None, bucket=bucket(dirty, pr, merged, checked, recent), base=base)


def cmd_audit(a, root):
    if not (a.paths or root): raise Fail('no repos.txt here or above; pass the repos to audit: ayws audit PATH...')
    anchors = [Path(git(p, 'rev-parse', '--show-toplevel')) for p in a.paths] if a.paths else [r.path for r in listed(root) if (r.path/'.git').exists()]
    now, rows = int(time.time()), []
    transcripts = a.transcripts or os.environ.get('PSTACK_TRANSCRIPTS_DIR', '')
    for anchor in anchors:
        main_wt = anchor_of(anchor)
        base = merge_base_ref(main_wt, a.base)
        if not a.base: print(f'warning: no --base given; MERGED checks {main_wt.name} against {base}', file=sys.stderr)
        prs = pr_states(main_wt)
        rows += [audit_row(wt, base, prs, transcripts, now) for wt in worktrees(main_wt)]
    rows.sort(key=lambda r: -r['size_kb'])
    def text(rows):
        cols = 'size', 'age_days', 'merged', 'dirty', 'remote', 'pr', 'last_chat', 'bucket', 'worktree'
        fmt = dict(age_days=lambda v: '?' if v is None else f'{v}d', merged=lambda v: 'YES' if v else 'no')
        out = ['SIZE\tAGE\tMERGED\tDIRTY\tREMOTE\tPR\tLAST_CHAT\tBUCKET\tWORKTREE']
        return '\n'.join(out + ['\t'.join(fmt.get(c, lambda v: '-' if v is None else str(v))(r[c]) for c in cols) for r in rows])
    return rows, text


def removal_blockers(wt):
    "Why removing worktree `wt` would lose work: uncommitted changes, or commits on its branch that no remote has"
    out = []
    if n := len(git(wt, 'status', '--porcelain').splitlines()): out.append(f'{n} uncommitted change(s)')
    if git_ok(wt, 'symbolic-ref', '-q', 'HEAD') and (n := int(git(wt, 'rev-list', '--count', 'HEAD', '--not', '--remotes'))): out.append(f'{n} commit(s) on no remote')
    return out


def cmd_rm(a, root):
    targets = [Path(p).absolute() for p in a.worktree]
    if a.task:
        if not root: raise Fail('no repos.txt here or above; pass --root DIR, or name worktrees with --worktree PATH')
        d = root/'workspaces'/a.task
        if d.is_dir(): targets += [d/n for n in a.repos] if a.repos else sorted(p for p in d.iterdir() if p.is_dir())
    plan, gone = [], []
    for wt in targets:
        if not wt.exists():
            gone.append(str(wt))
            continue
        try: anchor = anchor_of(wt)
        except Fail: raise Fail(f'{wt} is not a linked worktree of any git repo')
        if wt.resolve() == anchor: raise Fail(f'{wt} is a primary checkout; ayws rm removes only linked worktrees')
        if wt.resolve() not in [p.resolve() for p in worktrees(anchor)]: raise Fail(f'{wt} is not a linked worktree of {anchor}')
        if (why := removal_blockers(wt)) and not a.force: raise Fail(f"{wt} has {' and '.join(why)}; push or commit it, or pass --force to drop it")
        plan.append((anchor, wt))
    if not a.dry_run:
        for anchor, wt in plan:
            git(anchor, 'worktree', 'remove', '--force', str(wt), check=False)
            if wt.exists(): shutil.rmtree(wt)
            git(anchor, 'worktree', 'prune')
        if a.task and (d := root/'workspaces'/a.task).is_dir() and not any(d.iterdir()): d.rmdir()
    res = dict(removed=[str(wt) for _, wt in plan], already_gone=gone, dry_run=a.dry_run)
    def text(r):
        verb = 'would remove' if r['dry_run'] else 'removed'
        return '\n'.join([f'{verb} {p}' for p in r['removed']] + [f'already gone: {p}' for p in r['already_gone']]) or 'nothing to remove'
    return res, text


ENV_LINE = re.compile(r'\s*(?:export\s+)?([A-Za-z_]\w*)\s*=\s*(.*)')

def read_env(path, keys):
    "{key: value} for `keys` from dotenv file `path`; raises `Fail` naming any key it lacks"
    found = {}
    for line in Path(path).read_text().splitlines():
        if not (m := ENV_LINE.fullmatch(line)) or m[1] not in keys: continue
        v = m[2].strip()
        if v[:1] in ('"', "'") and (end := v.find(v[0], 1)) > 0:
            v = v[1:end]
            if m[2].strip()[0] == '"': v = v.encode().decode('unicode_escape')
        else: v = re.sub(r'\s+#.*$', '', v)
        found[m[1]] = v
    if missing := [k for k in keys if k not in found]: raise Fail(f"{path} lacks {', '.join(missing)}")
    return found


def cmd_env_run(a, root):
    cmd = a.cmd[1:] if a.cmd[:1] == ['--'] else a.cmd
    if not cmd: raise Fail('no command given; e.g. ayws env run --keys DATABASE_URL -- psql -c "select 1"')
    keys = [k for k in a.keys.split(',') if k]
    f = Path(a.file) if a.file else Path(sh('git', 'rev-parse', '--show-toplevel', check=False) or '.')/'.env'
    if not f.is_file(): raise Fail(f'no env file at {f}; pass --file PATH')
    env = {**os.environ, **read_env(f, keys)}
    try: os.execvpe(cmd[0], cmd, env)
    except OSError as e: raise Fail(f'cannot run {cmd[0]}: {e.strerror}')


COMMANDS = dict(
    sync=('pull the workspace, clone missing repos and pull the rest', cmd_sync,
          'Like fastws ws-sync: pull the workspace repo first and stop if that fails; clone every repo repos.txt and repos-local.txt list that is missing (repos/<name> unless a path is given); then run `git pull` on each checkout whose current branch moved on GitHub (all of them when gh cannot tell), in parallel. Nothing is reset, stashed or discarded: a pull that fails is reported and left alone. Warns when a checkout sits on a branch whose PR merged. Checkouts under repos/ that no list names are added to repos-local.txt, never deleted. When the root has .githooks/, sets core.hooksPath=.githooks on the root repo.',
          ['ayws sync', 'ayws sync --json | jq -r ".repos[] | select(.error) | .path"']),
    add=('list a repo in repos.txt and clone it', cmd_add,
         'Append OWNER/NAME to repos.txt (or repos-local.txt with --local) unless it is already listed, then clone it. Running it twice is a no-op. Clones from git@github.com:OWNER/NAME.git; set AYWS_GIT_URL (a template with {slug}) for another host.',
         ['ayws add acme/api', 'ayws add acme/notes --local', 'ayws add acme/site --path repos/personal/site']),
    new=('create task worktrees for one or more repos', cmd_new,
         'Fast-forward each clean anchor that tracks origin, then create workspaces/TASK/REPO on a new branch sess/TASK from the anchor upstream. Ignored, untracked .env and .env.* files (not example, sample, template or dist ones, nor under node_modules or .venv) and an ignored .claude/settings.local.json are symlinked in. Nothing is installed or run. A failure keeps the worktree it created and names it. TASK defaults to adjective-noun-HHMM; pass the printed name to add sibling repos later.',
         ['ayws new studio-chat', 'ayws new dashtoon-gateway studio-chat --task login-fix', 'ayws new frameo-pro --task login-fix', 'ayws new studio-chat --existing-branch origin/my-fix', 'ayws new studio-chat --env .env.local --link credentials.json']),
    review=('create a detached worktree at a pull request head', cmd_review,
            "Resolve the PR's head and base SHAs with gh, fetch refs/pull/N/head, check it still points at the head, and create a detached worktree at that SHA in workspaces/<repo>-<N>-r<k>/<repo>. The anchor is not changed, so it may be dirty or detached. Env files are linked as for `ayws new`.",
            ['ayws review https://github.com/acme/api/pull/42', 'ayws review 42 --repo api', 'ayws review 42 --repo api --head 3f2c...  # fail if the PR moved']),
    status=('show branch, changes, ahead/behind and PR state per task worktree', cmd_status,
            'One row per worktree under workspaces/ (or one task): branch, uncommitted change count, commits ahead of and behind the upstream, and the PR for the branch with its state. A merged PR is flagged with the command that removes the worktree. PR state needs gh.',
            ['ayws status', 'ayws status login-fix', 'ayws status --json | jq ".[] | select(.merged)"']),
    audit=('classify every linked worktree for cleanup (read-only)', cmd_audit,
           'For each anchor (or each PATH), list every linked worktree from `git worktree list` with size, age, whether HEAD is merged into the base, uncommitted work (wip = tracked edits, scratch = untracked files), remote state, PR state, the newest transcript that names it, and a suggested bucket. Set PSTACK_TRANSCRIPTS_DIR or --transcripts to an already-scoped transcript directory; without one every bucket stays review-history. Never deletes anything.',
           ['ayws audit', 'ayws audit --base origin/integration ~/code/api', 'ayws audit --transcripts ~/.claude/projects/-home-me-ws --json']),
    rm=('remove task worktrees, keeping their branches', cmd_rm,
        'Remove the worktrees of TASK (or only REPO...), or the linked worktrees named by --worktree, then prune and remove the empty task directory. Refuses a worktree with uncommitted changes or with commits on its branch that no remote has, unless --force. Branches are kept. Running it again is a no-op.',
        ['ayws rm login-fix', 'ayws rm login-fix studio-chat', 'ayws rm login-fix --dry-run', 'ayws rm --worktree ~/code/api/.worktrees/old --force']),
)


def parser():
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument('--root', help='workspace root (default: nearest directory above holding repos.txt)')
    common.add_argument('--json', action='store_true', help='print JSON instead of text')
    fmt = argparse.RawDescriptionHelpFormatter
    def examples(xs): return 'examples:\n' + '\n'.join(f'  {x}' for x in xs)
    ap = argparse.ArgumentParser(prog='ayws', formatter_class=fmt, description=__doc__ + ' The workspace root is the nearest directory holding repos.txt, which lists one `owner/name [path]` per line.',
                                 epilog=examples(['ayws sync', 'ayws new studio-chat --task login-fix', 'ayws status', 'ayws rm login-fix', 'ayws env run --keys DATABASE_URL -- psql -c "select 1"', 'ayws new --help']))
    sub = ap.add_subparsers(dest='command', required=True, metavar='COMMAND')
    ps = {name: sub.add_parser(name, parents=[common], help=h, description=d, epilog=examples(ex), formatter_class=fmt)
          for name, (h, _, d, ex) in COMMANDS.items()}
    ps['add'].add_argument('slug', metavar='OWNER/NAME')
    ps['add'].add_argument('--local', action='store_true', help='list it in repos-local.txt (gitignored) instead of repos.txt')
    ps['add'].add_argument('--path', help='anchor path relative to the root (default: repos/NAME)')
    p = ps['new']
    p.add_argument('repos', nargs='+', metavar='REPO', help='repo name or owner/name from repos.txt')
    p.add_argument('--task', help='task name; reuse one to add repos to an existing task')
    p.add_argument('--base', help='start point for the new branch (default: the anchor upstream, e.g. origin/main)')
    p.add_argument('--branch', help='new branch name (default: sess/TASK)')
    p.add_argument('--existing-branch', metavar='BRANCH', help='check out this local branch, or origin/BRANCH to track a remote one')
    p.add_argument('--env', action='append', default=[], metavar='PATH', help='link only these env files (repeatable); default: every ignored .env and .env.*')
    p.add_argument('--link', action='append', default=[], metavar='PATH', help='also link this ignored file (repeatable)')
    p = ps['review']
    p.add_argument('pr', metavar='PR', help='PR URL, or number with --repo')
    p.add_argument('--repo', help='repo name for a PR number (default: the repo of the current directory)')
    p.add_argument('--task', help='task name (default: <repo>-<N>-r<k>, the first k not taken)')
    p.add_argument('--head', metavar='SHA', help='fail unless the PR head is still this recorded SHA')
    ps['status'].add_argument('task', nargs='?', metavar='TASK')
    p = ps['audit']
    p.add_argument('paths', nargs='*', metavar='PATH', help='repos to audit (default: every listed anchor)')
    p.add_argument('-b', '--base', help='ref MERGED checks against (default: origin/HEAD, then origin/main, then origin/master)')
    p.add_argument('--transcripts', metavar='DIR', help='scoped transcript directory (default: $PSTACK_TRANSCRIPTS_DIR)')
    p = ps['rm']
    p.add_argument('task', nargs='?', metavar='TASK')
    p.add_argument('repos', nargs='*', metavar='REPO', help='only these repos of TASK')
    p.add_argument('--worktree', action='append', default=[], metavar='PATH', help='remove this linked worktree of any repo (repeatable)')
    p.add_argument('--force', action='store_true', help='remove even with uncommitted changes or unpushed commits')
    p.add_argument('--dry-run', action='store_true', help='print what would be removed')
    env = sub.add_parser('env', help='run a command with keys from the worktree env file', description='Commands that read the ignored env file of a worktree without printing values.')
    run = env.add_subparsers(dest='env_command', required=True, metavar='COMMAND').add_parser(
        'run', formatter_class=fmt, help='run CMD with only the named keys added from the env file',
        description='Read KEY=VALUE lines from the env file (default: .env at the top of the current git worktree), add only the named keys to the environment, and exec CMD. Values are never printed; a missing key fails with its name.',
        epilog=examples(['ayws env run --keys DATABASE_URL -- uv run scripts/psql-safe.py -- -c "select 1"', 'ayws env run --keys OPENAI_API_KEY,ANTHROPIC_API_KEY --file .env.local -- pytest -k live']))
    run.add_argument('--keys', required=True, metavar='K1,K2', help='comma-separated keys to pass')
    run.add_argument('--file', metavar='F', help='env file (default: <worktree>/.env)')
    run.add_argument('cmd', nargs=argparse.REMAINDER, metavar='-- CMD...')
    return ap


def main(argv=None):
    a = parser().parse_args(argv)
    try:
        if a.command == 'env': return cmd_env_run(a, None)
        try: root = Path(a.root).absolute() if a.root else find_root()
        except Fail:
            if a.command not in ('audit', 'rm'): raise
            root = None
        if a.command in ('new', 'review') and a.task and not NAME.fullmatch(a.task): raise Fail(f'task names use lowercase words and digits joined by hyphens, got {a.task!r}')
        if a.command == 'rm' and not (a.task or a.worktree): raise Fail('name a task or a worktree; e.g. ayws rm login-fix, or ayws rm --worktree PATH')
        res, text = COMMANDS[a.command][1](a, root)
    except Fail as e:
        print(f'error: {e}', file=sys.stderr)
        return 1
    print(json.dumps(res, indent=2) if a.json else text(res))
    return int(isinstance(res, dict) and res.get('ok') is False)


if __name__ == '__main__': sys.exit(main())
