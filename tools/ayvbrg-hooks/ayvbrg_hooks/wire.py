"Register `ayvbrg-hook` in the global hook config of Claude Code, Codex, Antigravity, and Grok. Pi loads the extension that install.sh links."

import copy, json, os, shlex
from pathlib import Path

__all__ = ['wire', 'WIRING']

CLAUDE_TOOLS = 'Bash|Read|Write|Edit|MultiEdit|NotebookEdit|Glob|Grep|mcp__.*'
# Grok's Agents Window matches its own tool names. Edit is Write, and an MCP tool is `MCP:<name>`.
CURSOR_TOOLS = 'Shell|Read|Write|Grep|WebFetch|WebSearch|Delete|Task|MCP:.*'
WIRING = dict(
    claude=[('guard', 'PreToolUse', CLAUDE_TOOLS), ('session-start', 'SessionStart', None), ('prompt', 'UserPromptSubmit', None), ('air', 'PostToolBatch', None), ('stop', 'Stop', None), ('style', 'PostToolUse', 'Write|Edit|MultiEdit|NotebookEdit')],
    codex=[('guard', 'PreToolUse', None), ('session-start', 'SessionStart', None), ('prompt', 'UserPromptSubmit', None), ('air', 'PostToolUse', None), ('stop', 'Stop', None), ('style', 'PostToolUse', None)],
    agy=[('guard', 'PreToolUse', '*'), ('session-start', 'SessionStart', None), ('prompt', 'PreInvocation', None), ('air', 'PostInvocation', None), ('stop', 'Stop', None), ('style', 'PostToolUse', 'write_file|edit_file')],
    # Same six hooks as Claude. The Agents Window has no PostToolBatch, so air counts each postToolUse.
    cursor=[('guard', 'preToolUse', CURSOR_TOOLS), ('session-start', 'sessionStart', None), ('prompt', 'beforeSubmitPrompt', None), ('air', 'postToolUse', None), ('stop', 'stop', None), ('style', 'postToolUse', 'Write')],
)
TIMEOUTS = dict(stop=120, style=45)


def _handler(bin, harness, event): return dict(type='command', command=f'{shlex.quote(str(bin))} {event} --harness {harness}', timeout=TIMEOUTS.get(event, 10))

def _ours(h): return 'ayvbrg-hook' in h.get('command', '')


def merged(cfg, bin, harness):
    "Claude or Codex config `cfg` with every ayvbrg-hook handler replaced by the current set; other handlers keep their place"
    cfg = copy.deepcopy(cfg)
    hooks = cfg.setdefault('hooks', {})
    for name, groups in list(hooks.items()):
        kept = [{**g, 'hooks': hs} for g in groups if (hs := [h for h in g.get('hooks', []) if not _ours(h)])]
        if kept: hooks[name] = kept
        else: del hooks[name]
    for event, name, matcher in WIRING[harness]:
        hooks.setdefault(name, []).append({**({'matcher': matcher} if matcher else {}), 'hooks': [_handler(bin, harness, event)]})
    return cfg


def _shaped(bin, harness, wiring):
    "Claude's hook-group shape for one runner: `{matcher, hooks:[{type, command, timeout}]}`"
    cfg = {'hooks': {}}
    for event, name, matcher in WIRING[wiring]:
        cfg['hooks'].setdefault(name, []).append({**({'matcher': matcher} if matcher else {}), 'hooks': [_handler(bin, harness, event)]})
    return cfg


def cursor_hooks(bin, existing):
    "Agents Window `hooks.json`: version 1, one command object per event. Other commands stay."
    cfg = copy.deepcopy(existing) if isinstance(existing, dict) else {}
    cfg['version'] = 1
    hooks = cfg.setdefault('hooks', {})
    ours_by_name = {}
    for event, name, matcher in WIRING['cursor']:
        ours = dict(command=f'{shlex.quote(str(bin))} {event} --harness cursor', timeout=TIMEOUTS.get(event, 10))
        if matcher: ours['matcher'] = matcher
        ours_by_name.setdefault(name, []).append(ours)
    for name, ours in ours_by_name.items():
        kept = [h for h in hooks.get(name, []) if isinstance(h, dict) and not _ours(h)]
        hooks[name] = kept + ours
    return cfg


def agy_hooks(bin):
    "The Antigravity plugin's hooks.json: tool events take matcher groups, the others take a flat handler list"
    spec = {}
    for event, name, matcher in WIRING['agy']:
        h = _handler(bin, 'agy', event)
        spec[name] = [dict(matcher=matcher, hooks=[h])] if matcher else [h]
    return {'ayvbrg': spec}


def _read(p):
    try: return json.loads(p.read_text())
    except FileNotFoundError: return {}

def _write(p, data):
    p = p.resolve()
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(f'.{os.getpid()}.tmp')
    tmp.write_text(json.dumps(data, indent=2) + '\n')
    if p.exists(): os.chmod(tmp, p.stat().st_mode)
    tmp.replace(p)


def targets(bin, home=None):
    "(path, wanted content) for each config file ayvbrg-hook owns or merges into"
    home = Path(home or Path.home())
    claude, codex, plugin = home/'.claude/settings.json', home/'.codex/hooks.json', home/'.gemini/config/plugins/ayvbrg'
    cursor, grok = home/'.cursor/hooks.json', home/'.grok/hooks/ayvbrg.json'
    return [(claude, merged(_read(claude), bin, 'claude')), (codex, merged(_read(codex), bin, 'codex')),
            (plugin/'plugin.json', dict(name='ayvbrg')), (plugin/'hooks.json', agy_hooks(bin)),
            (cursor, cursor_hooks(bin, _read(cursor))), (grok, _shaped(bin, 'cursor', 'claude'))]


def wire(bin, check=False, home=None):
    "Write each runner's hook config, or with `check` report drift; returns the exit code"
    drift = 0
    for path, want in targets(bin, home):
        same = path.exists() and _read(path) == want
        if check: print(f"{'wired' if same else 'stale'}  {path}")
        elif not same: _write(path, want)
        drift |= not same
    return int(check and drift)
