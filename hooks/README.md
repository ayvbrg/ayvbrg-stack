# ayvbrg-hooks

Runner hooks and prose scoring for ayvbrg-stack. `ayvbrg-hook` answers hook calls from Claude Code, Codex, Antigravity, and Pi. `slop-check` scores prose. This directory holds what the runners load: the global [`rules.toml`](rules.toml) and the [Pi extension](pi/ayvbrg-hooks.ts). Both commands are the Python package in [`tools/ayvbrg-hooks`](../tools/ayvbrg-hooks). The hooks port ideas from Answer.AI's [aai-coding harness](https://github.com/AnswerDotAI/aai-coding/blob/f858e0a2b228a91504bd211aa28a51903d0caa7f/aai_coding/harness.py), under the [Apache 2.0 license](../ANSWERAI-LICENSE).

## Install

[`install.sh`](../install.sh) runs `uv tool install --editable` on `tools/ayvbrg-hooks` with the `slop` extra, then `ayvbrg-hook wire` to register the hooks. Edits in the checkout take effect without a reinstall. To run a tool without installing it:

```bash
uvx --from 'git+https://github.com/ayvbrg/ayvbrg-stack#subdirectory=tools/ayvbrg-hooks' slop-check README.md
```

Run the tests from this directory with `uv run pytest`.

## ayvbrg-hook

```text
ayvbrg-hook EVENT --harness claude|codex|agy|pi    # hook JSON on stdin, the runner's reply on stdout
ayvbrg-hook wire [--check]                          # register the hooks, or report drift and exit 1
ayvbrg-hook rules [--format md|json] [-C DIR] [--check FILE | --write FILE]
```

Every event lets the call through on any error. It writes the error to stderr and exits 0.

| Event | What it does |
| --- | --- |
| `guard` | Before a tool runs, checks the `command`, `mcp`, and `edit` (`when = "before"`) rules from [`rules.toml`](#rulestoml). The first matching `block` rule denies the call with its message. Otherwise each matching `note` adds its message, and each `context` rule adds its text the first time the session touches one of its paths. With no rule files, the hook writes nothing. |
| `session-start` | Adds the text of each `context` rule with `when = "session-start"` on every start, resume and compaction, such as a project's memory index. After a compaction, tells the agent to reread `worker.md` if it had it, reread the skills it needs, reopen its todo list, and wait when no task is open. A Claude resume whose transcript compacted after the last session start gets the same text, prefixed with a line that the context was rebuilt. A plain resume tells the agent to check the branch and pull request state. A startup adds nothing else. A compaction also lets `context` rules inject again, since their text left the context. |
| `prompt` | Adds a notice for a prompt that ends in `?`, contains `please read`, is a bare `go` or `ok`, starts with `BTW `, or is a bare `'`, `.`, `;`, or `,`. It also delivers notes that waited from earlier hooks, such as slop findings, and resets the air counter. |
| `air` | Counts tool rounds per session in `$XDG_STATE_HOME/ayvbrg/air/<session>.json`. A new prompt or an assistant message of 100 or more characters resets the count. At 8 rounds, and every 5 rounds after, it asks the agent to write an update, quotes the last user request, and asks which recent tool call is most questionable. It skips subagents. |
| `stop` | Runs each `stop` rule's check. A `block` rule whose check prints something asks the agent to continue and fix it, once per turn; a second stop in the same turn turns it into a note. A `note` rule's message and output wait for the next prompt. Then it scores the final assistant message with [slopometer](https://github.com/AnswerDotAI/slopometer) when it has 40 or more words. When the worst finding is 12 or more, or the density is 20 or more, the top 8 findings wait for the next prompt. Slop scoring skips subagents. |
| `style` | After a file write, adds the message of each matching `edit` rule with `when = "after"`. Then, for a `.py` file, it runs `uvx --from fastaistyle chkstyle` on the file, so the project's `[tool.chkstyle]` config applies, and shows each finding once per session, up to 20 at a time, as a hint. It never fixes the file; run `chkstyle --fix` yourself for that, as Answer.AI does. It skips the file when a `ruff.toml`, `.ruff.toml`, `pyproject.toml` with a `[tool.ruff` or `[tool.black` table, or `.pre-commit-config.yaml` that mentions ruff or black sits between the file and its git root. Without `uvx`, or when chkstyle fails, it adds nothing. The chkstyle hint skips subagents. |

State files live under `$XDG_STATE_HOME/ayvbrg/`, default `~/.local/state/ayvbrg/`. Each write goes to a temporary file that replaces the old one. Files idle for 24 hours are deleted.

### rules.toml

`guard`, `style`, and `stop` read every `.agents/hooks/rules.toml` from the hook's working directory, and from the directory of each file the tool touches, up to the file system root, nearest first, then `$XDG_CONFIG_HOME/ayvbrg/rules.toml`. Rules in a project root therefore apply inside nested worktrees such as `workspaces/<task>/<repo>`. `install.sh` links [`rules.toml`](rules.toml) to the user file, so its rules apply in every project. A relative glob or file resolves against the rules root, the directory that holds the `.agents/` folder. In the user file it resolves against the hook's working directory.

Patterns are Python regexes. Globs match whole paths: `*` and `?` stay inside one path segment, `**` crosses segments, `dir/**` matches `dir` itself too, `{a,b}` matches either name, and `[...]` is a character class (`[!...]` negates). A relative glob matches only paths under the rules root. Every rule takes an optional `id` (stable, kebab-case, shown by `ayvbrg-hook rules`) and `source` (shown after the message). An unreadable file or a bad regex lets the call through.

```toml
[[command]]            # before a shell command
id = "no-pkill-f"
pattern = '\bp(kill|grep)\b[^;&|]*\s-f\b'   # re.search on the full command
unless = '--dry-run'   # optional: skip when this also matches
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
file = "memory/gateway.md"                  # text to add; or `message`, or both (message first)

[[context]]            # every session start, resume and compaction; needs no `path`
id = "memory-index"
when = "session-start"
message = "Workspace memory follows."
file = "memory/MEMORY.md"
```

With a `field` and no `match`, an `mcp` rule fires when the field is present, unless `missing = true`, which makes it fire only when the field is absent. A failing or timed-out `stop` check counts as passing. A `context` rule records its `id` in `$XDG_STATE_HOME/ayvbrg/context/<session>.json`, so it fires once per session; a rule without an `id` uses its file and path.

`ayvbrg-hook rules` prints every rule that applies in the current directory (`-C DIR` for another) as a Markdown table, in file order, or as JSON with `--format json`. It exits 1 and names each invalid rule: a missing required key, a bad regex, an unknown `action`, or a missing `context` file. `--write FILE` replaces the block between `<!-- rules:begin -->` and `<!-- rules:end -->` in FILE with the table, and `--check FILE` exits 1 when that block is stale, so a doc that lists the rules can be checked in CI.

```toml
compact = "Reread memory/MEMORY.md."
resume = "Run git fetch before you compare branches."
startup = "Read docs/TOC.md first."
```

### Runner support

`ayvbrg-hook wire` writes the hooks into `~/.claude/settings.json`, `~/.codex/hooks.json`, and an Antigravity plugin at `~/.gemini/config/plugins/ayvbrg/`. It keeps other hooks in those files. Pi loads [`pi/ayvbrg-hooks.ts`](pi/ayvbrg-hooks.ts), which `install.sh` links into `~/.pi/agent/extensions/`. T3 Code starts these runners, so the hooks also run under T3.

A project can register the same hooks in its own runner config, and pi can load this repo as a package (`"packages": ["git:github.com/ayvbrg/ayvbrg-stack"]` in `.pi/settings.json`; the root `package.json` exposes only the extension). When the global and project config both register a call, the second call with the same payload within 3 seconds repeats only the first call's deny, so notes, counters and state change once. Calls match on the parsed JSON, so a trailing newline that one path drops does not count as a difference. `AYVBRG_DEDUPE_SECONDS` sets the window.

slopometer is the optional `slop` extra. `install.sh` installs it. Without it, slop scoring in `stop` and `slop-check` fail open, which keeps a plain `uvx --from ... ayvbrg-hook` install small.

| Event | Claude Code | Codex | Antigravity | Pi extension |
| --- | --- | --- | --- | --- |
| `guard` | `PreToolUse`, matcher `Bash\|Read\|Write\|Edit\|MultiEdit\|NotebookEdit\|Glob\|Grep\|mcp__.*` | `PreToolUse`, every tool | `PreToolUse`, every tool | `tool_call`, every tool |
| `session-start` | `SessionStart` | `SessionStart` | `SessionStart`, startup only | `session_start`, `session_compact` |
| `prompt` | `UserPromptSubmit` | `UserPromptSubmit` | `PreInvocation` | `before_agent_start` |
| `air` | `PostToolBatch` | `PostToolUse` | `PostInvocation` | `turn_end` with tool results |
| `stop` | `Stop` | `Stop` | `Stop` | `agent_end` |
| `style` | `PostToolUse`, matcher `Write\|Edit\|MultiEdit\|NotebookEdit` | `PostToolUse`, every tool | `PostToolUse`, matcher `write_file\|edit_file` | `tool_result` on `edit` and `write` |

Each runner has six registrations, one per event.

Where a runner lacks an event, the hook does this instead:

- Antigravity has no compact or resume source on `SessionStart`. `prompt` watches the transcript for a new `CHECKPOINT` step and sends the compaction message on the next model call. Its `PreInvocation` fires before every model call, so `prompt` sends notices only once per user turn.
- Antigravity's `PreToolUse` and `PostToolUse` replies have no context field. A `note` rule's message, `context` text, and `style` findings wait and arrive on the next model call, after the tool ran. Its `Stop` hook continues the turn with `decision: "continue"` and reports `continuationActive`, which `stop` uses to ask only once. The name Antigravity gives an MCP tool call has not been seen in a live session, so `guard` runs on every tool there.
- Codex has no `PostToolBatch`, so `air` counts each tool call as a round. Codex runs each hook only after you accept it at the hook trust prompt.
- Codex code mode runs shell commands inside its JavaScript `exec` tool. `guard` checks only a tool input that has a `command` or `cmd` field, and never treats an `mcp*` tool's input as a shell command. No live Codex session has shown whether its `PreToolUse` fires for MCP tools; `mcp` rules match whatever tool name it sends. `style` reads file paths from a `file_path` or `path` field or from the `*** Add File:` and `*** Update File:` lines of an `apply_patch` body.
- No runner shows context from a `Stop` hook without continuing the turn, so slop findings and `stop` notes wait for the next prompt. Pi queues them with `deliverAs: "nextTurn"`. A `stop` block continues the turn: Claude Code and Codex through `decision: "block"` with `stop_hook_active` on the repeat, Pi through a follow-up message with `triggerTurn`, which the extension marks so the next `agent_end` sends `stop_hook_active`.
- Only Claude Code tells a resumed session that it compacted before, so only Claude gets the rebuilt-context message.
- Antigravity and Pi hooks cannot tell a subagent's call from the main agent's, so `air`, slop scoring, and the chkstyle hint run for both.

The Pi extension runs `$AYVBRG_HOOK` when set, else `~/.local/bin/ayvbrg-hook`, else `ayvbrg-hook` from `PATH`. It sends this JSON on stdin and reads `{"deny": ..., "context": ...}` back:

```json
{"cwd": "...", "session_id": "...", "tool_name": "...", "tool_input": {}, "prompt": "...", "source": "startup|resume|compact", "request": "...", "reply": "...", "stop_hook_active": false}
```

## slop-check

```bash
slop-check PR_BODY.md
gh pr view 12 --json body -q .body | slop-check -
```

It prints the density, the worst finding, and every finding. It exits 1 when the text crosses the thresholds `stop` uses and 0 for text under 40 words. The first score on a machine downloads slopometer's 40 MB language model.

