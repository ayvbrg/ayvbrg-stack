import json, os, re, subprocess, sys, time
from pathlib import Path
import pytest

FAKE_GH = '''#!/bin/sh
echo "$@" >> "$GH_LOG"
case "$1 $2" in
  "pr view") printf '%s\\n' "$GH_PR_VIEW" ;;
  "pr list") printf '%s\\n' "${GH_PR_LIST:-[]}" ;;
esac
'''
GITIGNORE = '.env\n.env.*\n!.env.example\n.claude/settings.local.json\ncredentials.json\n'


@pytest.fixture
def env(tmp_path, monkeypatch):
    "Git with no user config, a fake gh first on PATH, and clones from local bare repos"
    bin = tmp_path/'bin'
    bin.mkdir()
    (bin/'gh').write_text(FAKE_GH)
    (bin/'gh').chmod(0o755)
    e = dict(GIT_CONFIG_NOSYSTEM='1', GIT_CONFIG_GLOBAL='/dev/null', GIT_AUTHOR_NAME='T', GIT_AUTHOR_EMAIL='t@example.invalid', GIT_COMMITTER_NAME='T',
             GIT_COMMITTER_EMAIL='t@example.invalid', GIT_TERMINAL_PROMPT='0', PATH=f"{bin}:{os.environ['PATH']}", GH_LOG=str(tmp_path/'gh.log'),
             AYWS_GIT_URL=f'{tmp_path}/remotes/{{slug}}.git')
    for k, v in e.items(): monkeypatch.setenv(k, v)
    for k in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE', 'GIT_COMMON_DIR', 'PSTACK_TRANSCRIPTS_DIR'): monkeypatch.delenv(k, raising=False)
    return os.environ


def git(repo, *args): return subprocess.run(['git', '-C', str(repo), *args], capture_output=True, text=True, check=True).stdout.strip()

def run(*args, cwd):
    r = subprocess.run([sys.executable, '-m', 'ayvbrg_tools.ayws', *map(str, args)], capture_output=True, text=True, cwd=cwd)
    return r.returncode, r.stdout, r.stderr

def ok(*args, cwd):
    code, out, err = run(*args, cwd=cwd)
    assert code == 0, err or out
    return out

def fails(*args, cwd):
    code, out, err = run(*args, cwd=cwd)
    assert code == 1 and err.startswith('error: '), (code, out, err)
    return err


@pytest.fixture
def seed(tmp_path, env):
    "A working clone of origin acme/studio-chat; acme/frameo-pro is the same history under another name"
    seed = tmp_path/'seed'
    subprocess.run(['git', 'init', '-q', '-b', 'main', str(seed)], check=True)
    (seed/'.gitignore').write_text(GITIGNORE)
    (seed/'.env.example').write_text('tracked template\n')
    (seed/'app.txt').write_text('initial\n')
    (seed/'Makefile').write_text('setup install:\n\t@touch setup-was-run\n')
    git(seed, 'add', '.')
    git(seed, 'commit', '-qm', 'initial')
    for name in ('studio-chat', 'frameo-pro'):
        bare = tmp_path/f'remotes/acme/{name}.git'
        subprocess.run(['git', 'init', '-q', '--bare', str(bare)], check=True)
        git(bare, 'symbolic-ref', 'HEAD', 'refs/heads/main')
        git(seed, 'push', '-q', str(bare), 'main')
    git(seed, 'remote', 'add', 'origin', str(tmp_path/'remotes/acme/studio-chat.git'))
    git(seed, 'fetch', '-q', 'origin')
    git(seed, 'branch', '-q', '-u', 'origin/main')
    return seed


def commit(seed, text, msg='update', push='main'):
    with open(seed/'app.txt', 'a') as f: f.write(text)
    git(seed, 'commit', '-qam', msg)
    if push: git(seed, 'push', '-q', 'origin', f'HEAD:{push}')
    return git(seed, 'rev-parse', 'HEAD')


@pytest.fixture
def ws(tmp_path, seed):
    "A workspace (with a space in its path) whose two listed anchors `ayws sync` cloned, plus ignored local config in studio-chat"
    root = tmp_path/'work space'
    root.mkdir()
    (root/'repos.txt').write_text('# team repos\nacme/studio-chat\nacme/frameo-pro   # web\n')
    ok('sync', cwd=root)
    repo = root/'repos/studio-chat'
    for d in ('config with spaces', '.claude', 'node_modules/pkg', '.venv/pkg'): (repo/d).mkdir(parents=True)
    (repo/'.env').write_text('inert fixture; $(touch should-not-execute)\nDATABASE_URL="postgres://u:secret@h/db"\nOTHER=x # comment\n')
    (repo/'config with spaces/.env.local').write_text('nested\n')
    (repo/'.env.template').write_text('ignored template\n')
    (repo/'.claude/settings.local.json').write_text('{}\n')
    (repo/'credentials.json').write_text('{}\n')
    (repo/'node_modules/pkg/.env').write_text('dep\n')
    (repo/'.venv/pkg/.env').write_text('dep\n')
    (repo/'.env.z-broken').symlink_to(tmp_path/'missing')
    return root


def test_help_has_examples(ws):
    assert 'examples:' in ok('--help', cwd=ws)
    for cmd in ('sync', 'add', 'new', 'review', 'status', 'audit', 'rm', 'env run'): assert 'examples:' in ok(*cmd.split(), '--help', cwd=ws), cmd

def test_invalid_arguments(ws):
    assert run('new', 'studio-chat', '--base', cwd=ws)[0] == 2
    assert 'task names' in fails('new', 'studio-chat', '--task', '../escape', cwd=ws)
    assert 'cannot be combined' in fails('new', 'studio-chat', '--existing-branch', 'main', '--base', 'origin/main', cwd=ws)
    assert 'ayws add OWNER/nope' in fails('new', 'nope', cwd=ws)
    assert 'no repos.txt' in fails('status', cwd=ws.parent)


def test_sync_pulls_keeps_local_work_and_adopts_unlisted(ws, seed):
    repo = ws/'repos/studio-chat'
    (repo/'scratch.txt').write_text('untracked\n')
    head = commit(seed, 'remote\n')
    stray = ws/'repos/stray'
    subprocess.run(['git', 'clone', '-q', str(ws.parent/'remotes/acme/studio-chat.git'), str(stray)], check=True)
    git(stray, 'remote', 'set-url', 'origin', 'git@github.com:acme/stray.git')
    (ws/'.githooks').mkdir()
    subprocess.run(['git', 'init', '-q', str(ws)], check=True)
    res = json.loads(ok('sync', '--json', cwd=ws))
    assert res['ok'] and [r['repo'] for r in res['repos']] == ['acme/studio-chat', 'acme/frameo-pro'] and res['added_local'] == ['acme/stray']
    assert git(repo, 'rev-parse', 'HEAD') == head and (repo/'scratch.txt').is_file() and (repo/'.env').is_file()
    assert 'acme/stray' in (ws/'repos-local.txt').read_text() and git(ws, 'config', 'core.hooksPath') == '.githooks'

def test_sync_reports_a_failed_pull_and_discards_nothing(ws, seed):
    repo = ws/'repos/studio-chat'
    (repo/'app.txt').write_text('local edit\n')
    git(repo, 'commit', '-qam', 'local commit')
    mine = git(repo, 'rev-parse', 'HEAD')
    commit(seed, 'remote\n')
    code, out, _ = run('sync', cwd=ws)
    assert code == 1 and '✗ repos/studio-chat' in out and '✓ repos/frameo-pro' in out
    assert git(repo, 'rev-parse', 'HEAD') == mine and (repo/'app.txt').read_text() == 'local edit\n'

def test_add_lists_and_clones_once(ws, tmp_path):
    bare = tmp_path/'remotes/acme/notes.git'
    subprocess.run(['git', 'clone', '-q', '--bare', str(tmp_path/'remotes/acme/studio-chat.git'), str(bare)], check=True)
    assert 'listed in repos-local.txt, cloned into repos/personal/notes' in ok('add', 'acme/notes', '--local', '--path', 'repos/personal/notes', cwd=ws)
    assert (ws/'repos-local.txt').read_text() == 'acme/notes repos/personal/notes\n' and (ws/'repos/personal/notes/.git').exists()
    assert 'already listed, already cloned' in ok('add', 'acme/notes', cwd=ws)
    assert 'acme/notes' not in (ws/'repos.txt').read_text()
    assert 'expected OWNER/NAME' in fails('add', 'notes', cwd=ws)


def test_new_fast_forwards_and_links_local_config(ws, seed):
    head = commit(seed, 'remote update\n')
    out = ok('new', 'studio-chat', '--task', 'swift-fix-1430', '--link', 'credentials.json', cwd=ws)
    repo, wt = ws/'repos/studio-chat', ws/'workspaces/swift-fix-1430/studio-chat'
    assert out.startswith('task: swift-fix-1430\n') and f'cd {wt}' in out
    assert git(repo, 'rev-parse', 'HEAD') == head == git(wt, 'rev-parse', 'HEAD') and git(wt, 'branch', '--show-current') == 'sess/swift-fix-1430'
    for rel in ('.env', 'config with spaces/.env.local', '.claude/settings.local.json', 'credentials.json'):
        assert (wt/rel).is_symlink() and os.readlink(wt/rel) == str(repo/rel), rel
    assert (wt/'.env.example').is_file() and not (wt/'.env.example').is_symlink()
    assert not any((wt/p).exists() or (wt/p).is_symlink() for p in ('.env.template', '.env.z-broken', 'node_modules', '.venv', 'setup-was-run'))
    assert not (repo/'should-not-execute').exists() and git(wt, 'status', '--porcelain') == ''

def test_new_several_repos_in_one_task_and_existing_destination(ws):
    res = json.loads(ok('new', 'studio-chat', 'frameo-pro', '--task', 'pair', '--json', cwd=ws))
    assert [w['repo'] for w in res['worktrees']] == ['studio-chat', 'frameo-pro'] and res['worktrees'][1]['links'] == []
    assert 'already exists' in fails('new', 'studio-chat', '--task', 'pair', cwd=ws)
    assert (ws/'workspaces/pair/studio-chat/.env').is_symlink()

def test_new_generates_unique_names(ws):
    names = [json.loads(ok('new', 'frameo-pro', '--json', cwd=ws))['task'] for _ in range(2)]
    words = '(swift|bright|clever|smooth|quick|clean|sharp|neat|cool|fast)-(fix|task|work|dev|patch|branch|code|build|test|run)-[0-9]{4}'
    assert all(re.fullmatch(words, n) for n in names) and names[0] != names[1]

def test_new_env_selection_and_link_rules(ws):
    ok('new', 'studio-chat', '--task', 'sel', '--env', 'config with spaces/.env.local', cwd=ws)
    assert not (ws/'workspaces/sel/studio-chat/.env').exists() and (ws/'workspaces/sel/studio-chat/config with spaces/.env.local').is_symlink()
    assert 'tracked' in fails('new', 'studio-chat', '--task', 'bad', '--link', 'app.txt', cwd=ws)
    assert 'plain relative' in fails('new', 'studio-chat', '--task', 'bad', '--link', '../credentials.json', cwd=ws)
    assert '--env expects' in fails('new', 'studio-chat', '--task', 'bad', '--env', 'credentials.json', cwd=ws)
    assert not (ws/'workspaces/bad').exists()

def test_new_existing_branches(ws, seed):
    repo = ws/'repos/studio-chat'
    git(repo, 'branch', 'local-feature')
    ok('new', 'studio-chat', '--task', 'local-task', '--existing-branch', 'local-feature', cwd=ws)
    fails('new', 'studio-chat', '--task', 'occupied', '--existing-branch', 'local-feature', cwd=ws)
    assert not (ws/'workspaces/occupied').exists()
    git(seed, 'push', '-q', 'origin', 'HEAD:refs/heads/remote-feature')
    ok('new', 'studio-chat', '--task', 'remote-task', '--existing-branch', 'origin/remote-feature', cwd=ws)
    assert git(ws/'workspaces/remote-task/studio-chat', 'rev-parse', '--abbrev-ref', '@{upstream}') == 'origin/remote-feature'

def test_new_refuses_dirty_detached_ahead_and_diverged_anchors(ws, seed):
    repo = ws/'repos/studio-chat'
    (repo/'app.txt').write_text('dirty\n')
    assert 'local changes' in fails('new', 'studio-chat', '--task', 'dirty-task', cwd=ws)
    assert (repo/'app.txt').read_text() == 'dirty\n' and not (ws/'workspaces/dirty-task').exists()
    git(repo, 'checkout', '-q', '--', 'app.txt')
    git(repo, 'checkout', '-q', '--detach')
    assert 'detached' in fails('new', 'studio-chat', cwd=ws)
    git(repo, 'checkout', '-q', 'main')
    ahead = commit(repo, 'local only\n', push=None)
    assert 'ahead of or diverged' in fails('new', 'studio-chat', cwd=ws)
    commit(seed, 'diverging\n')
    assert 'ahead of or diverged' in fails('new', 'studio-chat', cwd=ws)
    assert git(repo, 'rev-parse', 'HEAD') == ahead

def test_new_keeps_a_tracked_destination_and_the_worktree(ws, seed):
    git(seed, 'checkout', '-q', '-b', 'tracked-env')
    (seed/'.env').write_text('tracked branch\n')
    git(seed, 'add', '-f', '.env')
    git(seed, 'commit', '-qm', 'tracked env')
    git(seed, 'push', '-q', str(ws.parent/'remotes/acme/frameo-pro.git'), 'tracked-env')
    (ws/'repos/frameo-pro/.env').write_text('local\n')
    err = fails('new', 'frameo-pro', '--task', 'kept', '--base', 'origin/tracked-env', cwd=ws)
    wt = ws/'workspaces/kept/frameo-pro'
    assert f'worktree kept for inspection: {wt}' in err and (wt/'.env').read_text() == 'tracked branch\n' and not (wt/'.env').is_symlink()

def test_new_never_links_through_a_symlinked_parent(ws, seed, tmp_path):
    outside = tmp_path/'outside'
    outside.mkdir()
    git(seed, 'checkout', '-q', '-b', 'symlink-parent')
    (seed/'config with spaces').symlink_to(outside)
    git(seed, 'add', 'config with spaces')
    git(seed, 'commit', '-qm', 'symlink parent')
    git(seed, 'push', '-q', 'origin', 'symlink-parent')
    assert 'symlink' in fails('new', 'studio-chat', '--task', 'sym', '--base', 'origin/symlink-parent', cwd=ws)
    assert not (outside/'.env.local').exists() and not (ws/'workspaces/sym/studio-chat/.env').is_symlink()


@pytest.fixture
def pr(ws, seed, env):
    "PR 42 on acme/studio-chat: refs/pull/42/head on origin, and gh reporting its head and base"
    base = git(seed, 'rev-parse', 'HEAD')
    git(seed, 'checkout', '-q', '-b', 'pr-feature')
    head = commit(seed, 'PR change\n', push='refs/pull/42/head')
    env['GH_PR_VIEW'] = json.dumps(dict(number=42, url='https://github.com/acme/studio-chat/pull/42', headRefOid=head, baseRefOid=base))
    return head, base

def test_review_checks_out_the_exact_head_and_leaves_the_anchor(ws, pr, env):
    head, _ = pr
    repo = ws/'repos/studio-chat'
    (repo/'app.txt').write_text('dirty\n')
    git(repo, 'add', 'app.txt')
    index, anchor_head = git(repo, 'write-tree'), git(repo, 'rev-parse', 'HEAD')
    res = json.loads(ok('review', 'https://github.com/acme/studio-chat/pull/42', '--json', cwd=ws))
    wt = ws/'workspaces/studio-chat-42-r1/studio-chat'
    assert res['task'] == 'studio-chat-42-r1' and git(wt, 'rev-parse', 'HEAD') == head and git(wt, 'branch', '--show-current') == ''
    assert (wt/'.env').is_symlink() and git(repo, 'rev-parse', 'HEAD') == anchor_head and git(repo, 'write-tree') == index
    assert git(repo, 'for-each-ref', 'refs/worktree-setup') == '' and '-R acme/studio-chat' in Path(env['GH_LOG']).read_text()
    git(repo, 'checkout', '-q', '--detach')
    assert json.loads(ok('review', '42', '--repo', 'studio-chat', '--json', cwd=ws))['task'] == 'studio-chat-42-r2'

def test_review_refuses_a_moved_head(ws, pr, env):
    head, base = pr
    assert 'not the recorded' in fails('review', '42', '--repo', 'studio-chat', '--head', base, cwd=ws)
    env['GH_PR_VIEW'] = json.dumps(dict(number=42, headRefOid=base, baseRefOid=base))
    assert 'the PR moved' in fails('review', '42', '--repo', 'studio-chat', '--task', 'moved', cwd=ws)
    assert not (ws/'workspaces/moved').exists() and git(ws/'repos/studio-chat', 'for-each-ref', 'refs/worktree-setup') == ''

def test_review_needs_a_repo_for_a_bare_number(ws, pr):
    assert '--repo NAME' in fails('review', '42', cwd=ws)
    assert json.loads(ok('review', '42', '--json', cwd=ws/'repos/studio-chat'))['worktrees'][0]['head'] == pr[0]


def test_status_reports_changes_and_merged_prs(ws, env):
    ok('new', 'studio-chat', 'frameo-pro', '--task', 'stat', cwd=ws)
    wt = ws/'workspaces/stat/studio-chat'
    commit(wt, 'work\n', push=None)
    (wt/'new.txt').write_text('x')
    env['GH_PR_LIST'] = json.dumps([dict(number=7, state='MERGED', headRefName='sess/stat')])
    rows = json.loads(ok('status', '--json', cwd=ws))
    sc = next(r for r in rows if r['repo'] == 'studio-chat')
    assert (sc['branch'], sc['dirty'], sc['ahead'], sc['behind'], sc['pr'], sc['merged']) == ('sess/stat', 1, None, None, 7, True)
    assert 'merged; remove with: ayws rm stat studio-chat' in ok('status', 'stat', cwd=ws)
    git(wt, 'push', '-q', 'origin', 'HEAD:refs/heads/sess/stat')
    git(wt, 'branch', '-q', '-u', 'origin/sess/stat')
    commit(wt, 'more\n', push=None)
    sc = next(r for r in json.loads(ok('status', 'stat', '--json', cwd=ws)) if r['repo'] == 'studio-chat')
    assert (sc['ahead'], sc['behind'], sc['upstream']) == (1, 0, 'origin/sess/stat')
    assert 'no task nope' in fails('status', 'nope', cwd=ws)


def test_rm_refuses_lost_work_unless_forced(ws):
    ok('new', 'studio-chat', 'frameo-pro', '--task', 'gone', cwd=ws)
    sc, fp = ws/'workspaces/gone/studio-chat', ws/'workspaces/gone/frameo-pro'
    (sc/'new.txt').write_text('x')
    assert 'uncommitted' in fails('rm', 'gone', cwd=ws) and sc.exists() and fp.exists()
    (sc/'new.txt').unlink()
    commit(fp, 'local\n', push=None)
    assert '1 commit(s) on no remote' in fails('rm', 'gone', 'frameo-pro', cwd=ws)
    assert ok('rm', 'gone', '--dry-run', '--force', cwd=ws).startswith('would remove') and fp.exists()
    assert ok('rm', 'gone', 'studio-chat', cwd=ws) == f'removed {sc}\n' and fp.exists()
    ok('rm', 'gone', '--force', cwd=ws)
    assert not (ws/'workspaces/gone').exists() and git(ws/'repos/frameo-pro', 'rev-parse', '-q', '--verify', 'refs/heads/sess/gone')
    assert ok('rm', 'gone', cwd=ws) == 'nothing to remove\n'

def test_rm_removes_ignored_leftovers_and_refuses_strangers(ws, tmp_path):
    ok('new', 'studio-chat', '--task', 'junk', cwd=ws)
    wt = ws/'workspaces/junk/studio-chat'
    (wt/'credentials.json').write_text('{}')
    ok('rm', '--worktree', wt, cwd=tmp_path)
    assert not wt.exists() and str(wt) not in git(ws/'repos/studio-chat', 'worktree', 'list')
    (tmp_path/'stranger').mkdir()
    assert 'not a linked worktree' in fails('rm', '--worktree', tmp_path/'stranger', cwd=ws)
    assert 'primary checkout' in fails('rm', '--worktree', tmp_path/'seed', cwd=ws)
    assert 'primary checkout' in fails('rm', '--worktree', ws/'repos/studio-chat', cwd=ws)
    assert (ws/'repos/studio-chat/.git').exists()


@pytest.fixture
def lone(tmp_path, env):
    "A repo outside any workspace with one linked worktree `candidate`, pushed to origin as `integration`"
    remote, repo, cand = tmp_path/'lone.git', tmp_path/'lone', tmp_path/'candidate'
    subprocess.run(['git', 'init', '-q', '--bare', str(remote)], check=True)
    subprocess.run(['git', 'init', '-q', '-b', 'main', str(repo)], check=True)
    git(repo, 'commit', '-q', '--allow-empty', '-m', 'main')
    git(repo, 'remote', 'add', 'origin', str(remote))
    git(repo, 'push', '-q', 'origin', 'main')
    git(repo, 'symbolic-ref', 'refs/remotes/origin/HEAD', 'refs/remotes/origin/main')
    git(repo, 'worktree', 'add', '-q', '-b', 'candidate', str(cand))
    git(cand, 'commit', '-q', '--allow-empty', '-m', 'candidate')
    git(repo, 'push', '-q', 'origin', 'candidate:integration')
    return repo, cand

def audit(repo, *args):
    code, out, err = run('audit', '--json', *args, repo, cwd=repo.parent)
    assert code == 0, err
    rows = json.loads(out)
    assert len(rows) == 1
    return rows[0], err

def test_audit_base_resolution(lone):
    repo, _ = lone
    row, err = audit(repo)
    assert (row['merged'], row['bucket'], row['base']) == (False, 'review-history', 'origin/main') and 'no --base given' in err
    assert audit(repo, '--base', 'origin/integration')[0]['merged'] and git(repo, 'show-ref', '--verify', 'refs/remotes/origin/integration')
    assert audit(repo, '-b', 'candidate')[0]['merged']
    git(repo, 'symbolic-ref', 'refs/remotes/origin/HEAD', 'refs/remotes/origin/integration')
    assert audit(repo)[0]['base'] == 'origin/integration'
    git(repo, 'symbolic-ref', '--delete', 'refs/remotes/origin/HEAD')
    git(repo, 'update-ref', 'refs/remotes/origin/master', 'refs/remotes/origin/main')
    git(repo, 'update-ref', '-d', 'refs/remotes/origin/main')
    assert audit(repo)[0]['base'] == 'origin/master'
    git(repo, 'update-ref', '-d', 'refs/remotes/origin/master')
    assert 'no base ref' in fails('audit', repo, cwd=repo.parent)
    assert 'base ref not found' in fails('audit', '-b', 'missing', repo, cwd=repo.parent)

def test_audit_buckets(lone, tmp_path, env):
    repo, cand = lone
    hist = tmp_path/'history'
    hist.mkdir()
    assert audit(repo, '-b', 'candidate', '--transcripts', hist)[0]['bucket'] == 'safe'
    chat = hist/'chat.jsonl'
    chat.write_text(f'{cand}/\n')
    os.utime(chat, (time.mktime((2020, 1, 2, 0, 0, 0, 0, 0, -1)),) * 2)
    env['PSTACK_TRANSCRIPTS_DIR'] = str(hist)
    row = audit(repo, '-b', 'candidate')[0]
    assert (row['bucket'], row['last_chat']) == ('safe', '2020-01-02')
    chat.touch()
    assert audit(repo, '-b', 'candidate')[0]['bucket'] == 'verify-recent-chat'
    env['GH_PR_LIST'] = json.dumps([dict(number=7, state='OPEN', headRefName='candidate')])
    assert audit(repo, '-b', 'candidate')[0]['bucket'] == 'hold-open-pr'
    (cand/'tracked').write_text('x')
    git(cand, 'add', 'tracked')
    row = audit(repo, '-b', 'candidate')[0]
    assert (row['bucket'], row['dirty'], row['pr']) == ('hold-wip', 'wip:1', '#7/OPEN')
    assert ok('audit', '-b', 'candidate', repo, cwd=repo.parent).splitlines()[0].startswith('SIZE\tAGE\tMERGED')


def test_new_root_anchor_allows_dirty_root_and_sync_still_adopts(tmp_path, seed):
    bare = tmp_path/'remotes/acme/home-ws.git'
    subprocess.run(['git', 'init', '-q', '--bare', str(bare)], check=True)
    git(bare, 'symbolic-ref', 'HEAD', 'refs/heads/main')
    root = tmp_path/'home-ws'
    subprocess.run(['git', 'init', '-q', '-b', 'main', str(root)], check=True)
    (root/'.gitignore').write_text('/repos/\n/workspaces/\n.env\n')
    (root/'repos.txt').write_text('acme/home-ws .\nacme/studio-chat\n')
    (root/'note.txt').write_text('v1\n')
    git(root, 'add', '.')
    git(root, 'commit', '-qm', 'initial')
    git(root, 'remote', 'add', 'origin', str(bare))
    git(root, 'push', '-q', '-u', 'origin', 'main')
    ok('sync', cwd=root)
    other = tmp_path/'other-home'
    subprocess.run(['git', 'clone', '-q', str(bare), str(other)], check=True)
    (other/'note.txt').write_text('v2\n')
    git(other, 'commit', '-qam', 'remote update')
    git(other, 'push', '-q', 'origin', 'main')
    remote_head = git(other, 'rev-parse', 'HEAD')
    (root/'note.txt').write_text('dirty root\n')
    (root/'untracked.txt').write_text('scratch\n')
    (root/'.env').write_text('ROOT=1\n')
    (root/'repos/studio-chat/.env').write_text('CHILD=1\n')
    res = json.loads(ok('new', 'home-ws', '--task', 'root-wt', '--json', cwd=root))
    wt = root/'workspaces/root-wt/home-ws'
    assert git(wt, 'rev-parse', 'HEAD') == remote_head and (wt/'note.txt').read_text() == 'v2\n'
    assert (root/'note.txt').read_text() == 'dirty root\n' and (root/'untracked.txt').is_file()
    assert res['worktrees'][0]['links'] == ['.env'] and (wt/'.env').is_symlink()
    assert 'primary checkout' in fails('rm', '--worktree', root, cwd=root)
    ok('rm', 'root-wt', cwd=root)
    stray = root/'repos/stray'
    subprocess.run(['git', 'clone', '-q', str(tmp_path/'remotes/acme/studio-chat.git'), str(stray)], check=True)
    git(stray, 'remote', 'set-url', 'origin', 'git@github.com:acme/stray.git')
    git(root, 'checkout', '-q', '--', 'note.txt')
    sync = json.loads(ok('sync', '--json', cwd=root))
    assert sync['ok'] and [r['repo'] for r in sync['repos']] == ['acme/studio-chat'] and sync['added_local'] == ['acme/stray']


def test_env_run_passes_only_named_keys(ws):
    ok('new', 'studio-chat', '--task', 'envy', cwd=ws)
    wt = ws/'workspaces/envy/studio-chat'
    code, out, err = run('env', 'run', '--keys', 'DATABASE_URL,OTHER', '--', sys.executable, '-c', 'import os; print(os.environ["DATABASE_URL"], os.environ["OTHER"], "inert" in os.environ)', cwd=wt)
    assert (code, out, err) == (0, 'postgres://u:secret@h/db x False\n', '')
    err = fails('env', 'run', '--keys', 'NOPE', '--', 'true', cwd=wt)
    assert 'lacks NOPE' in err and 'secret' not in err
    assert run('env', 'run', '--keys', 'OTHER', '--file', wt/'.env', '--', 'sh', '-c', 'exit 3', cwd=ws)[0] == 3
