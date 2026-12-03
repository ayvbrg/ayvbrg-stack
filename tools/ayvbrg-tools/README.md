# ayvbrg-tools

Command line tools for ayvbrg-stack. `ayvbrg-hook` answers hook calls from Claude Code, Codex, Antigravity, and Pi. `slop-check` scores prose. `t3-thread` reads T3 Code threads. `net-loc` measures a branch's net lines of code. The hooks port ideas from Answer.AI's [aai-coding harness](https://github.com/AnswerDotAI/aai-coding/blob/f858e0a2b228a91504bd211aa28a51903d0caa7f/aai_coding/harness.py), under the [Apache 2.0 license](../../ANSWERAI-LICENSE).

## Install

[`install.sh`](../../install.sh) runs `uv tool install --editable` on this directory, then `ayvbrg-hook wire` to register the hooks. Edits in the checkout take effect without a reinstall. To run a tool without installing it:

```bash
uvx --from 'git+https://github.com/ayvbrg/ayvbrg-stack#subdirectory=tools/ayvbrg-tools' t3-thread list
```

Run the tests from this directory with `uv run pytest`.

## ayvbrg-hook

```text
ayvbrg-hook EVENT --harness claude|codex|agy|pi    # hook JSON on stdin, the runner's reply on stdout
ayvbrg-hook wire [--check]                          # register the hooks, or report drift and exit 1
```

Every event lets the call through on any error. It writes the error to stderr and exits 0.

| Event | What it does |
| --- | --- |
| `guard` | Matches the shell command against the correction-guard rules. A `block` rule denies the call with its message. Each `note` rule adds its message as context. With no rule files, the hook writes nothing. |
| `session-start` | After a compaction, tells the agent to reread `worker.md` if it had it, reread the skills it needs, reopen its todo list, and wait when no task is open. A Claude resume whose transcript compacted after the last session start gets the same text, prefixed with a line that the context was rebuilt. A plain resume tells the agent to check the branch and pull request state. A startup adds nothing. Then it appends the project text from `session-start.toml`. |
| `prompt` | Adds a notice for a prompt that ends in `?`, contains `please read`, is a bare `go` or `ok`, starts with `BTW `, or is a bare `'`, `.`, `;`, or `,`. It also delivers notes that waited from earlier hooks, such as slop findings, and resets the air counter. |
| `air` | Counts tool rounds per session in `$XDG_STATE_HOME/ayvbrg/air/<session>.json`. A new prompt or an assistant message of 100 or more characters resets the count. At 8 rounds, and every 5 rounds after, it asks the agent to write an update, quotes the last user request, and asks which recent tool call is most questionable. It skips subagents. |
| `slop` | Scores the final assistant message with [slopometer](https://github.com/AnswerDotAI/slopometer) when it has 40 or more words. When the worst finding is 12 or more, or the density is 20 or more, the top 8 findings wait for the next prompt. It skips subagents. |

State files live under `$XDG_STATE_HOME/ayvbrg/`, default `~/.local/state/ayvbrg/`. Each write goes to a temporary file that replaces the old one. Files idle for 24 hours are deleted.

### Rule files

The `guard` event reads every `.agents/hooks/correction-guard.toml` from the hook's working directory up to the file system root, nearest first, then `$XDG_CONFIG_HOME/ayvbrg/correction-guard.toml`. Rules in a project root therefore apply inside nested worktrees such as `workspaces/<task>/<repo>`.

```toml
[[rule]]
pattern = '\bgit\b[^;&|\n]*\bworktree\s+add\b'   # Python regex, re.search on the full command
action = "block"                                  # "block" denies the call, "note" adds context
message = "Create worktrees with scripts/create-worktree.sh."
source = "docs/agents/correction-rules.md"        # optional, shown after the message
```

The first matching `block` rule wins. When no rule blocks, every matching `note` is shown.

The `session-start` event reads every `.agents/hooks/session-start.toml` the same way, nearest first. Each file may set the string keys `compact`, `resume`, and `startup`. The text for the session's kind comes after the generic message. A Claude resume that rebuilt a compacted context uses `compact`.

```toml
compact = "Reread memory/MEMORY.md."
resume = "Run git fetch before you compare branches."
startup = "Read docs/TOC.md first."
```

### Runner support

`ayvbrg-hook wire` writes the hooks into `~/.claude/settings.json`, `~/.codex/hooks.json`, and an Antigravity plugin at `~/.gemini/config/plugins/ayvbrg/`. It keeps other hooks in those files. Pi loads [`pi/ayvbrg-hooks.ts`](pi/ayvbrg-hooks.ts), which `install.sh` links into `~/.pi/agent/extensions/`. T3 Code starts these runners, so the hooks also run under T3.

A project can register the same hooks in its own runner config, and pi can load this repo as a package (`"packages": ["git:github.com/ayvbrg/ayvbrg-stack"]` in `.pi/settings.json`; the root `package.json` exposes only the extension). When the global and project config both register a call, the second identical call within 3 seconds repeats only the first call's deny, so notes, counters and state change once. `AYVBRG_DEDUPE_SECONDS` sets the window.

slopometer is the optional `slop` extra. `install.sh` installs it. Without it, `slop` and `slop-check` fail open, which keeps a plain `uvx --from ... ayvbrg-hook` install small.

| Event | Claude Code | Codex | Antigravity | Pi extension |
| --- | --- | --- | --- | --- |
| `guard` | `PreToolUse`, matcher `Bash` | `PreToolUse`, every tool | `PreToolUse`, matcher `run_command` | `tool_call` on `bash` |
| `session-start` | `SessionStart` | `SessionStart` | `SessionStart`, startup only | `session_start`, `session_compact` |
| `prompt` | `UserPromptSubmit` | `UserPromptSubmit` | `PreInvocation` | `before_agent_start` |
| `air` | `PostToolBatch` | `PostToolUse` | `PostInvocation` | `turn_end` with tool results |
| `slop` | `Stop` | `Stop` | `Stop` | `agent_end` |

Where a runner lacks an event, the hook does this instead:

- Antigravity has no compact or resume source on `SessionStart`. `prompt` watches the transcript for a new `CHECKPOINT` step and sends the compaction message on the next model call. Its `PreInvocation` fires before every model call, so `prompt` sends notices only once per user turn.
- Antigravity's `PreToolUse` reply has no context field. A `note` rule's message waits and arrives on the next model call.
- Codex has no `PostToolBatch`, so `air` counts each tool call as a round. Codex runs each hook only after you accept it at the hook trust prompt.
- Codex code mode runs shell commands inside its JavaScript `exec` tool. `guard` checks only a tool input that has a `command` or `cmd` field.
- No runner shows context from a `Stop` hook without continuing the turn, so slop findings wait for the next prompt. Pi queues them with `deliverAs: "nextTurn"`.
- Only Claude Code tells a resumed session that it compacted before, so only Claude gets the rebuilt-context message.
- Antigravity and Pi hooks cannot tell a subagent's call from the main agent's, so `air` and `slop` run for both.

The Pi extension runs `$AYVBRG_HOOK` when set, else `~/.local/bin/ayvbrg-hook`, else `ayvbrg-hook` from `PATH`. It sends this JSON on stdin and reads `{"deny": ..., "context": ...}` back:

```json
{"cwd": "...", "session_id": "...", "command": "...", "prompt": "...", "source": "startup|resume|compact", "request": "...", "reply": "..."}
```

## slop-check

```bash
slop-check PR_BODY.md
gh pr view 12 --json body -q .body | slop-check -
```

It prints the density, the worst finding, and every finding. It exits 1 when the text crosses the `slop` thresholds and 0 for text under 40 words. The first score on a machine downloads slopometer's 40 MB language model.

## t3-thread

```text
t3-thread [--db PATH] list [--project ID_PREFIX_OR_TITLE] [--limit N]
t3-thread [--db PATH] export THREAD [--format md|ipynb] [-o PATH] [--max-chars N]
t3-thread [--db PATH] brief THREAD [--budget TOKENS]
```

`THREAD` is a thread id or a unique prefix of one. The tool opens `~/.t3/userdata/statev2.sqlite` with `mode=ro`, so it cannot write to the store.

- `list` prints the update time, provider, id, title, and project of recent threads, newest first.
- `export` writes the thread's messages, tool calls, file changes, subagents, and todo lists in time order, under one heading per run. It cuts each tool input and output to `--max-chars`, default 2000. The notebook format puts each shell command in a code cell with its output.
- `brief` prints a handoff to paste into a new thread. It takes the goal from the first user message and adds the last three user requests, open todo items, linked pull requests, subagents, touched files, recent commands, and the latest assistant reply. It cuts the text until it fits the token budget, default 2000 tokens at four characters per token. It calls no model, so the same thread state gives the same brief.

## net-loc

```bash
net-loc            # against the merge base with origin/main, or main
net-loc v1.2.0
```

It prints the net change in code lines for each file between the base and `HEAD`, then the total. It leaves out tests, comments, Python docstrings, notebooks, Markdown and other docs, license files, and lock files.
