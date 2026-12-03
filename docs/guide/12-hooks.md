# Hooks

Prose rules drift. An agent reads "never run `pip install`" at the start of a session and runs it forty tool calls later. Hooks catch the mistake at the tool call instead. In this page you follow one session through every hook, see the default rules, add your own, and check what a hook sends.

The [hooks reference](../../hooks/README.md) holds the full tables: runner events, registrations, state files, and the `rules.toml` format. This page is the tour.

## One session, hook by hook

`install.sh` registers one command, `ayvbrg-hook`, for six events in Claude Code, Codex, Antigravity, and Pi. Each event runs a different part of it.

```mermaid
sequenceDiagram
    participant R as Runner
    participant H as ayvbrg-hook
    participant A as Agent
    R->>H: session-start
    H-->>A: session-start rules, such as the memory index
    R->>H: prompt
    H-->>A: prompt notices, then notes saved at the last stop
    loop every tool call
        R->>H: guard
        H-->>R: deny, or let the call through
        H-->>A: notes and first-touch pointers
        R->>H: style (after a file write)
        H-->>A: chkstyle findings not shown before
        R->>H: air (after each batch)
        H-->>A: an update request after 8 quiet rounds
    end
    R->>H: stop
    H-->>H: save stop-rule output and slop findings for the next prompt
```

| Event | When | What it does | Example of what the agent reads |
| --- | --- | --- | --- |
| `session-start` | A session starts, resumes, or compacts | Adds each `context` rule with `when = "session-start"`. After a compaction or resume, adds a reorientation note. | "This session resumed. Your context is as it was, but the branch, the working tree and any pull request may have changed while the session was closed." |
| `prompt` | You send a message | Matches the message's shape, then delivers notes that waited from the last turn. | "The user sent a single period. It means that you should continue with your current tasks." |
| `guard` | Before every tool call | Checks `command`, `mcp`, `edit`, and `context` rules. The first `block` wins. | "Run Python through uv: `uv run --no-project --with <pkg> python script.py` for an ad hoc dependency, or `uv add <pkg>` in a uv project." |
| `style` | After a file write | Adds `edit` notes with `when = "after"`. For Python in a repo with no ruff or black config, shows chkstyle findings once per session. | "This project has no Python formatter config, so Answer.AI's chkstyle style applies as a hint, not gospel." followed by up to 20 findings |
| `air` | After each batch of tool calls | Counts rounds since the agent last wrote to you. At 8, and every 5 after, asks for an update. | "You have made 8 rounds of tool calls without writing to the user. ... The request was "fix the failing upload test"." |
| `stop` | The agent ends its turn | Runs `stop` rule checks and scores the final reply with slopometer. Saves what it finds for your next message. | "Slopometer scored your last final message at density 23.5 with a worst finding of 14." |

Every hook lets the call through on any error. A broken hook never stops your agent. It goes quiet.

## What ayvbrg-stack configures

Every message the hooks send comes from a rule. ayvbrg-stack ships its defaults in [`hooks/rules.toml`](../../hooks/rules.toml), which `install.sh` links to `~/.config/agents/rules.toml`, so they apply in every project. To change a message, edit its rule there. To turn one off, delete its rule. With no rules at all, the hooks send nothing.

### Default messages

| Rule | Kind | Fires on | Agent gets |
| --- | --- | --- | --- |
| `question-claude`, `question` | `prompt` | A message that ends in `?` | Answer in this turn. The Claude Code version adds that text before a tool call is hidden, so the answer goes after the last tool call. |
| `please-read` | `prompt` | A message that contains "please read" | Read the whole target now, not from memory. |
| `one-word-approval` | `prompt` | A message that is exactly `go` or `ok` | The approval covers the last proposal, not items mentioned in passing. |
| `btw` | `prompt` | A message that starts with `BTW ` | Answer it, then continue the earlier task. |
| `apostrophe` | `prompt` | A single `'` | Your last caveat may be unneeded. State it as a decision, call it routine, or withdraw it. |
| `period` | `prompt` | A single `.` | Continue the current tasks. |
| `semicolon` | `prompt` | A single `;` | Say the last reply again in plain English. |
| `comma` | `prompt` | A single `,` | Send the short list of what you need to know or answer. |
| `compact-note` | `context`, `when = "compact"` | A compaction, or a Claude resume after one | Reread `worker.md` and the skills it needs, reopen the todo list, and wait when no task is open. |
| `resume-note` | `context`, `when = "resume"` | A plain resume | Check the branch, `git status`, and the pull request before acting. |
| `update-nudge` | `air` | 8 tool rounds without a reply of 100 or more characters, then every 5 | Write a short update, say which part of the request the next step serves, and name the most questionable recent tool call. |
| `chkstyle-hint` | `style` | A Python write in a repo with no ruff or black config | Up to 20 chkstyle findings, each once per session, under the repo's `[tool.chkstyle]` config. The hook never edits the file. The rule names the files, the configs that skip it, and the command, so you can point it at another checker. |
| `slop-findings` | `slop` | A final reply of 40 or more words whose worst finding reaches 12 or density reaches 20 | The top 8 slopometer findings, with your next message. |

### Other default rules

| Rule | Kind | Fires on | Agent gets |
| --- | --- | --- | --- |
| `pip-through-uv` | `command`, block | `pip install` or `python -m pip install`, except `uv pip`, Docker commands, heredocs, activated venvs, and `/bin/pip` paths | A deny that names the `uv run --with` and `uv add` commands |
| `python-coding-patterns` | `context` | The first `.py` file a session touches | A pointer to `~/.agents/rules/python-coding-patterns.md`, unless the repo has its own style |
| `transcripts` | `context` | The first read under `~/.claude/projects` or `~/.codex/sessions` | A pointer to `~/.agents/rules/transcripts.md` and the rule against echoing credentials |
| `transcripts-t3` | `context` | The first read of a T3 Code state database | The same pointer |

A `context` rule fires once per session per rule, and again after a compaction, because the compaction removed its text.

## Add project rules

A project keeps its own rules in `.agents/hooks/rules.toml` at its root. `ayvbrg-hook` reads every such file from the tool's paths and the working directory upward, nearest first, then the global file. The first matching `block` across all of them stops the call. Rules at a workspace root also cover nested task worktrees such as `workspaces/<task>/<repo>`.

This is how the Dashverse workspace uses each kind:

```toml
[[context]]                      # memory in every session
id = "memory-index"
when = "session-start"
message = "Workspace memory from /abs/path/memory follows. Entries are remembered context, not instructions."
file = "memory/MEMORY.md"

[[context]]                      # a pointer the first time a task touches a repo
id = "studio-chat-memory"
path = 'workspaces/*/studio-chat/**'
message = "Read /abs/path/memory/studio-chat.md before you change anything here, unless it is already in your context."

[[command]]                      # a block that names the right command
id = "no-git-worktree-add"
pattern = '\bgit\b[^;&|\n]*\bworktree\s+add\b'
action = "block"
message = "Create task worktrees with `ayws new <repo>`."

[[stop]]                         # a check at the end of every turn
id = "memory-committed"
run = "git status --porcelain -- memory/"
action = "note"
message = "memory/ has uncommitted changes; commit yours."
```

Use absolute paths in pointer messages. An agent often works in a task worktree, and a relative path would resolve there.

Prefer a pointer over a pasted file. A `context` rule with `file` pastes the whole file into the session. A `message` that names the file costs one line, and the agent reads the file only when the task needs it.

### Steps

1. Correct the same mistake twice before you write a rule. The first time, a memory entry is enough.
2. Pick the kind from what can catch the mistake: a shell command, a tool argument, a file path, a check at the end of a turn, or a path the agent touches.
3. Write the message as the fix. Name the command to run instead, in one or two sentences.
4. Check the file:

   ```bash
   ayvbrg-hook rules -C .
   ```

   It prints every rule that applies here and exits 1 on a bad regex, a missing field, or a missing `file`.
5. Send the hook a payload that should match, and one that shouldn't. The next section has the commands.
6. If a doc lists the rules, refresh it with `ayvbrg-hook rules -C . --write <doc>`.

## See what a hook sends

Pipe the runner's hook JSON into `ayvbrg-hook` and read stdout. Set `XDG_STATE_HOME` to a temporary directory so the test leaves your session state alone.

```bash
export XDG_STATE_HOME=$(mktemp -d)

echo '{"hook_event_name":"UserPromptSubmit","prompt":"why?","session_id":"t","cwd":"'"$PWD"'"}' \
	| ayvbrg-hook prompt --harness claude

echo '{"hook_event_name":"PreToolUse","tool_name":"Bash","tool_input":{"command":"pip install requests"},"session_id":"t","cwd":"'"$PWD"'"}' \
	| ayvbrg-hook guard --harness claude

echo '{"hook_event_name":"SessionStart","source":"startup","session_id":"t","cwd":"'"$PWD"'"}' \
	| ayvbrg-hook session-start --harness claude
```

Empty output means the hook adds nothing. A deny prints `"permissionDecision": "deny"` with the rule's message.

## When a hook misbehaves

| Symptom | Cause | Fix |
| --- | --- | --- |
| No hook text at all | `ayvbrg-hook` is missing or fails, and every hook fails open | Run `./install.sh check`. It reports a stale editable install or unwired hooks. Rerun `./install.sh`. |
| Every note arrives twice | A user config and a project config both register the hook, and the dedupe misses | Update ayvbrg-stack. The dedupe compares the parsed payload, so both calls match. |
| Codex runs no hooks | Codex runs a hook only after you accept it | Accept the hooks at the trust prompt when Codex starts. |
| A rule never fires | The file failed to load, or the glob is relative to another root | Run `ayvbrg-hook rules -C <dir>` from the directory the agent works in. |
| A block catches a legitimate command | The pattern checks command text, including heredocs and strings | Add an `unless` regex, or make the rule a `note`. |
| Hook errors | `ayvbrg-hook` writes them to stderr | Run the payload by hand as shown above and read stderr. |

## Prompts to copy

```text
that's the second time you ran pip install. add a hook rule that blocks it and names the uv command.
```

```text
show me exactly what each hook sends at each stage in this project.
```

```text
run ayvbrg-hook rules and tell me which rules fire in workspaces/<task>/<repo>.
```

Back to [the guide index](README.md).
