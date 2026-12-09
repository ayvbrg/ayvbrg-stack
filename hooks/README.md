# Hooks

`ayvbrg-hook` adds text to an agent's context at fixed points in a session, and it can stop a tool call. Claude Code, Codex, Antigravity, Pi, and Grok each call it. This page says what runs at each point, what it reads, and what the agent gets.

This directory holds what the runners load: the global [`rules.toml`](rules.toml) and the [Pi extension](pi/ayvbrg-hooks.ts). The `ayvbrg-hook` and `slop-check` commands are the Python package in [`tools/ayvbrg-hooks`](../tools/ayvbrg-hooks). The hooks port ideas from Answer.AI's [aai-coding harness](https://github.com/AnswerDotAI/aai-coding/blob/f858e0a2b228a91504bd211aa28a51903d0caa7f/aai_coding/harness.py), under the [Apache 2.0 license](../ANSWERAI-LICENSE).

## What runs when

| Stage | Hook | Reads | The agent gets | Can block |
| --- | --- | --- | --- | --- |
| Session starts, resumes, or compacts | `session-start` | `context` rules whose `when` is `session-start`, `startup`, `resume`, or `compact`; the Claude transcript on a resume | The text of each matching rule, such as a memory index on every start and a reorientation note after a compaction. A Claude resume after a compaction counts as `compact`. | No |
| User sends a prompt | `prompt` | `prompt` rules; notes saved by earlier hooks | The message of each `prompt` rule whose `pattern` matches the message, then the saved notes. | No |
| Before a tool call | `guard` | `command`, `mcp`, `edit` (`when = "before"`), and `context` rules | The message of the first matching `block` rule, which denies the call. Otherwise each matching `note` message, and each `context` rule's text the first time the session touches its path. | Yes |
| After a file write | `style` | `edit` rules with `when = "after"`; `style` rules | Each matching `edit` note. For each `style` rule whose `path` covers a written file, and whose `skip` files are absent, the rule's `run` command checks the files. The agent gets the rule's `message` and up to `max` new findings, each once per session. The hook never changes a file. | No |
| After tool calls | `air` | The `air` rule; the transcript's last user request and last reply | After `after` tool rounds without a reply of 100 or more characters, and every `every` rounds after that, the rule's message with `{n}` and the quoted request filled in. | No |
| Turn ends | `stop` | `stop` rules; the `slop` rule; the final reply | Nothing in this turn. Output from `stop` rules, and the `slop` rule's message when slopometer scores the final reply over its limits, wait for the next prompt. A `block` stop rule makes the agent continue once instead. | Continue once |

Every message comes from a rule. With no rules file, the hooks send nothing. The shipped [`rules.toml`](rules.toml) holds the default messages; edit or delete them there. Every hook lets the call through on any error. It writes the error to stderr and exits 0.

### Runner events

| Hook | Claude Code | Codex | Antigravity | Pi extension | Grok |
| --- | --- | --- | --- | --- | --- |
| `session-start` | `SessionStart` | `SessionStart` | `SessionStart`, startup only | `session_start`, `session_compact` | `sessionStart`, and `SessionStart` on the terminal |
| `prompt` | `UserPromptSubmit` | `UserPromptSubmit` | `PreInvocation` | `before_agent_start` | `beforeSubmitPrompt`, and `UserPromptSubmit` on the terminal |
| `guard` | `PreToolUse`, matcher `Bash\|Read\|Write\|Edit\|MultiEdit\|NotebookEdit\|Glob\|Grep\|mcp__.*` | `PreToolUse`, every tool | `PreToolUse`, every tool | `tool_call`, every tool | `preToolUse`, matcher `Shell\|Read\|Write\|Grep\|WebFetch\|WebSearch\|Delete\|Task\|MCP:.*`. The terminal file uses Claude's matcher |
| `style` | `PostToolUse`, matcher `Write\|Edit\|MultiEdit\|NotebookEdit` | `PostToolUse`, every tool | `PostToolUse`, matcher `write_file\|edit_file` | `tool_result` on `edit` and `write` | `postToolUse`, matcher `Write` |
| `air` | `PostToolBatch` | `PostToolUse` | `PostInvocation` | `turn_end` with tool results | `postToolUse`, every tool. The terminal file uses `PostToolBatch` |
| `stop` | `Stop` | `Stop` | `Stop` | `agent_end` | `stop`, and `Stop` on the terminal |

### Where the hooks are registered

| Runner | User config, written by `install.sh` | Optional project config |
| --- | --- | --- |
| Claude Code | `~/.claude/settings.json`, by `ayvbrg-hook wire` | `.claude/settings.json` |
| Codex | `~/.codex/hooks.json`, by `ayvbrg-hook wire` | `.codex/hooks.json` |
| Antigravity | `~/.gemini/config/plugins/ayvbrg/`, by `ayvbrg-hook wire` | `.agents/hooks.json` |
| Pi | `~/.pi/agent/extensions/ayvbrg-hooks.ts`, a link to [`pi/ayvbrg-hooks.ts`](pi/ayvbrg-hooks.ts) | `"packages": ["git:github.com/ayvbrg/ayvbrg-stack"]` in `.pi/settings.json` |
| Grok Agents Window | `~/.cursor/hooks.json`, by `ayvbrg-hook wire` | `.cursor/hooks.json` |
| Grok terminal | `~/.grok/hooks/ayvbrg.json`, by `ayvbrg-hook wire`. Same events and matchers as Claude Code | `<project>/.grok/hooks/*.json` |

`wire` keeps any other hooks in those files. T3 Code starts these runners, so the hooks also run under T3. With both a user and a project config, each event runs twice. `ayvbrg-hook` repeats only the first call's deny for a second call with the same parsed payload within 3 seconds, so notes, counters, and state change once. `AYVBRG_DEDUPE_SECONDS` sets the window.

### Files the hooks keep

| File under `$XDG_STATE_HOME/agents/` | Holds |
| --- | --- |
| `pending/<session>.json` | Notes a hook could not send at its event, delivered at the next prompt |
| `context/<session>.json` | `context` rule ids already sent; a compaction clears it |
| `air/<session>.json` | The tool-round count and the last nudge |
| `style/<session>.json` | chkstyle findings already shown |
| `seen/` | Recent calls, for the 3-second dedupe |
| `fires/<UTC date>.jsonl` | One line for each rule that sent its text: time, runner, event, session, working directory, rule id, kind, action, and rules file. No command text and no file content |

`$XDG_STATE_HOME` defaults to `~/.local/state`. Each write replaces the file through a temporary copy. Files idle for 24 hours are deleted. Fire logs are kept for 90 days.

To count how often a rule fired, read `fires/`. A transcript is a worse source: only some runners record hook output, and two rules can share a message.

## rules.toml

Every hook reads every `.agents/hooks/rules.toml` from the hook's working directory, and from the directory of each file the tool touches, up to the file system root, nearest first. Then they read `$XDG_CONFIG_HOME/agents/rules.toml`, which `install.sh` links to [`rules.toml`](rules.toml) here, so its rules apply in every project. Rules in a project root also apply inside nested worktrees such as `workspaces/<task>/<repo>`.

| Kind | Checked by | Fires on | Actions |
| --- | --- | --- | --- |
| `command` | `guard` | a shell command that matches `pattern`, optionally only in a `cwd` glob and optionally without its heredoc bodies | `block`, `note` |
| `mcp` | `guard` | a tool call whose name matches `tool`, optionally with a `field` that matches `match` or is missing | `block`, `note` |
| `edit` | `guard` (`when = "before"`) or `style` (`when = "after"`) | a file write at a matching `path`, optionally with new text that matches `content` | `block`, `note` before; note after |
| `stop` | `stop` | the end of a turn, when the `run` check prints something | `block` continues once; `note` waits for the next prompt |
| `context` | `guard`, or `session-start` with `when` set to `session-start`, `startup`, `resume`, or `compact` | the first touch of a matching `path` in a session, or a session start of that kind | adds `message`, then the `file` text |
| `prompt` | `prompt` | a user message that matches `pattern`, on the runners in the optional `harness` list | adds `message` |
| `air` | `air` | `after` tool rounds without a reply, then every `every` rounds; the nearest `air` rule wins | adds `message`, with `{n}` and `{quote}` filled in |
| `slop` | `stop` | a final reply of `min_words` or more (default 40) whose slopometer worst finding reaches `worst` or density reaches `density`; shows `top` findings (default 8) | adds `message` at the next prompt, with `{density}`, `{worst}`, `{density_limit}`, `{worst_limit}`, and `{rows}` filled in |
| `style` | `style` | a write to a file under `path`, unless a `skip` file sits between it and its git root | runs `run` with `{files}` filled in, and adds `message` with up to `max` (default 20) output lines that match `match`, each once per session |

Patterns are Python regexes. Globs match whole paths. `*` and `?` stay inside one path segment, `**` crosses segments, `dir/**` matches `dir` too, `{a,b}` matches either name, `[...]` is a character class (`[!...]` negates), and `~/` is the home directory. A relative glob or `file` resolves against the rules root, the directory that holds `.agents/`. In the user file it resolves against the hook's working directory. Every rule takes an optional `id`, stable and kebab-case, and an optional `source`, shown after the message. An unreadable file or a bad regex lets the call through.

```toml
[[command]]            # before a shell command
id = "no-pkill-f"
pattern = '\bp(kill|grep)\b[^;&|]*\s-f\b'   # re.search on the full command
unless = '--dry-run'   # optional: skip when this also matches
heredocs = false       # optional: match the command with its heredoc bodies cut out; a body fed to sh, bash, zsh or ssh stays
cwd = 'workspaces/**'  # optional: only when the command runs here (a leading `cd DIR &&` counts)
action = "block"       # block denies the call, note adds context
message = "Kill by PID."

[[mcp]]                # before a tool call, matched by tool name
id = "pr-read-no-blank"
tool = 'pull_request_read$'   # re.search on the tool name, e.g. mcp__t3-code__pull_request_read
field = "environmentId"       # optional dotted path into the tool input
match = '^$'                  # optional regex on the field (or the whole input as JSON when no field)
missing = false               # optional: true also fires when the field is absent
action = "block"
message = "Omit environmentId instead of passing an empty string."

[[edit]]               # a file write: Write, Edit, MultiEdit, NotebookEdit, apply_patch, edit_file, Pi write and edit
id = "anchors-read-only"
path = 'repos/**'
content = 'print\('    # optional: on the new text (written content, replacement strings, added patch lines)
exists = true          # optional: true only for existing files, false only for new ones
when = "before"        # before (guard, can block) or after (style, note only)
action = "block"
message = "Edit the task worktree, not the anchor."

[[stop]]               # when the agent ends its turn
id = "memory-committed"
run = "git status --porcelain -- memory/"   # sh -c in the rules root, 10 second limit; fires on non-empty stdout
action = "block"       # block asks the agent to continue, note waits for the next prompt
message = "Commit memory/ before you stop."

[[context]]            # once per session per id, the first time a tool touches a matching path
id = "gateway-memory"
path = 'workspaces/*/dashtoon-gateway/**'   # a file path in the tool input, or the shell command's directory
message = "Read /abs/path/memory/gateway.md before you change anything here."

[[style]]              # after a write; any checker, each finding once per session
id = "chkstyle-hint"
path = '/**/*.py'
skip = [{ file = "ruff.toml" }, { file = "pyproject.toml", content = '^\[tool\.(ruff|black)\b' }]   # skip when found up to the git root
run = "uvx --quiet --from fastaistyle chkstyle {files}"   # sh -c from the temp directory, 30 second limit (timeout)
match = '^# (.+)$'     # optional: output lines to show; group 1 when present
max = 20
message = "Style findings follow."

[[context]]            # every session start, resume, and compaction; needs no path
id = "memory-index"
when = "session-start"
message = "Workspace memory follows."
file = "memory/MEMORY.md"                   # added after the message; a missing file keeps the message
```

With a `field` and no `match`, an `mcp` rule fires when the field is present. With `missing = true` it fires only when the field is absent. A failing or timed-out `stop` check counts as passing. A rule without an `id` is tracked by its file and path.

`ayvbrg-hook rules` prints every rule that applies in the current directory, or in `-C DIR`, as a Markdown table in file order, or as JSON with `--format json`. It exits 1 and names each invalid rule: a missing required key, a bad regex, an unknown `action` or `when`, or a missing `context` file. `--write FILE` replaces the block between `<!-- rules:begin -->` and `<!-- rules:end -->` in FILE with the table, and `--check FILE` exits 1 when that block is stale.

## Runner differences

- Antigravity has no compact or resume source on `SessionStart`. `prompt` watches the transcript for a new `CHECKPOINT` step and sends the compaction note on the next model call. Its `PreInvocation` fires before every model call, so `prompt` sends notices once per user turn.
- Antigravity's `PreToolUse` and `PostToolUse` replies have no context field. `note` messages, `context` text, and `style` findings wait for the next model call. Its `Stop` hook continues the turn with `decision: "continue"` and reports `continuationActive`, which `stop` uses to ask once. No live session has shown the name Antigravity gives an MCP tool call, so `guard` runs on every tool there.
- Codex has no `PostToolBatch`, so `air` counts each tool call as a round. Codex runs each hook only after you accept it at the hook trust prompt.
- Grok's Agents Window has no `PostToolBatch` either, so `air` counts each `postToolUse`. A deny there is `permission: "deny"`. The terminal UI file uses Claude's event names. Its `PreToolUse` deny is `decision: "deny"`, and its `Stop` deny is `decision: "block"`. `loop_count` above 0 is the same signal as Claude's `stop_hook_active`.
- Codex code mode runs shell commands inside its JavaScript `exec` tool. `guard` checks only a tool input with a `command` or `cmd` field, and never treats an `mcp*` tool's input as a shell command. No live Codex session has shown whether its `PreToolUse` fires for MCP tools. `style` reads paths from a `file_path` or `path` field, or from the `*** Add File:` and `*** Update File:` lines of an `apply_patch` body.
- No runner shows context from a `Stop` hook without continuing the turn. Pi queues `stop` notes with `deliverAs: "nextTurn"`. A `stop` block continues the turn through `decision: "block"` in Claude Code and Codex, and through a follow-up message with `triggerTurn` in Pi.
- Only Claude Code tells a resumed session that it compacted before, so only Claude treats that resume as `compact`.
- `air` reads the arguments of a Claude Code slash command as the user's request, without T3 citation blocks.
- Antigravity and Pi cannot tell a subagent's call from the main agent's, so `air`, slop scoring, and chkstyle findings run for both.

The Pi extension runs `$AYVBRG_HOOK` when set, else `~/.local/bin/ayvbrg-hook`, else `ayvbrg-hook` from `PATH`. It sends this JSON on stdin and reads `{"deny": ..., "context": ...}` back:

```json
{"cwd": "...", "session_id": "...", "tool_name": "...", "tool_input": {}, "prompt": "...", "source": "startup|resume|compact", "request": "...", "reply": "...", "stop_hook_active": false}
```

## Install and run

[`install.sh`](../install.sh) runs `uv tool install --editable` on `tools/ayvbrg-hooks` with the `slop` extra, then `ayvbrg-hook wire`. Edits in the checkout take effect without a reinstall. slopometer is the `slop` extra. Without it, slop scoring and `slop-check` let everything through.

```text
ayvbrg-hook EVENT --harness claude|codex|agy|pi|cursor    # hook JSON on stdin, the runner's reply on stdout
ayvbrg-hook wire [--check]                          # register the hooks, or report drift and exit 1
ayvbrg-hook rules [--format md|json] [-C DIR] [--check FILE | --write FILE]
```

`slop-check` scores prose with slopometer. It exits 1 when the worst finding reaches 12 or the density reaches 20, and 0 for text under 40 words. The first score on a machine downloads slopometer's 40 MB language model.

```bash
slop-check PR_BODY.md
gh pr view 12 --json body -q .body | slop-check -
uvx --from 'git+https://github.com/ayvbrg/ayvbrg-stack#subdirectory=tools/ayvbrg-hooks' slop-check README.md
```

Run the tests from `tools/ayvbrg-hooks` with `uv run --group dev pytest`.
