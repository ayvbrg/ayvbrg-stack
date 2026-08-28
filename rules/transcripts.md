---
description: Where this machine's agent transcripts live, and how to read them. Fires before mining chat history, and whenever a skill says to resolve the transcript store.
globs:
alwaysApply: false
---

# Transcripts

Read this before any skill that mines chat history: `recall`, `reflect`,
`show-me-your-work`, `automate-me`.

Five harnesses write history on this machine, in three formats. Read the store
belonging to the harness you are running in. Reading another harness's store is
allowed only when the user asks for it by name.

**Never glob across every workspace.** Each store is keyed by working directory.
Filter to the active one. A cross-workspace sweep reads private chats from
unrelated projects, including work repositories.

## Claude Code — JSONL

    ~/.claude/projects/<slug>/<uuid>.jsonl

`<slug>` is the absolute workspace path with the leading `/` dropped and every
`/` turned into `-`, so `/Users/you/proj` becomes `-Users-you-proj`. One JSON
object per line, one line per message.

## Codex — JSONL

    ~/.codex/sessions/<YYYY>/<MM>/<DD>/rollout-<timestamp>-<uuid>.jsonl

Partitioned by date, not by workspace. Filter to the workspace by reading each
session's opening record.

## Pi — JSONL

    ~/.pi/agent/sessions/--<slug>--/<timestamp>_<uuid>.jsonl

`<slug>` follows the Claude Code rule but is wrapped in leading and trailing
double dashes.

## OpenCode — SQLite

    ~/.local/share/opencode/opencode.db

Open it read-only: `sqlite3 "file:$HOME/.local/share/opencode/opencode.db?mode=ro"`.
Never open it read-write while OpenCode is running. Messages live in `session`,
`message`, and `part`; join `part` to `message` to `session`, and scope by the
session's project directory. The file is multiple gigabytes, so always filter in
SQL rather than dumping it.

## T3 — SQLite

    ~/.t3/userdata/state.sqlite

Open it read-only. The readable history lives in the `projection_*` tables:
`projection_projects`, `projection_threads`, `projection_thread_messages`,
`projection_turns`. Scope by project.

## Handling what you find

A transcript is private material. Quote from it into the current session only.
Do not copy transcript contents into a repository, a vault, a ticket, or any
message that leaves the session. Report what you learned, not what was said.

Transcripts routinely contain pasted credentials. If you encounter one, tell the
user which store and which date it is in so they can rotate it. Never echo the
secret itself.
