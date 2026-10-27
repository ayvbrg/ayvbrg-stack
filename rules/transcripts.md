---
description: Access boundaries and local stores for agent chat history. Read before accessing stored history through app tools or transcript files.
globs:
alwaysApply: true
---

# Transcripts

## Access and scope

Read relevant history when it helps complete the task, including recall, resumption, reflection, worktree cleanup, and checking a run's decisions. Start with the current conversation and project. Use another app's records for the same project when the relevant work happened there. Cross-project reads require the task to include those projects, such as an explicit cross-project recall or cleanup scope. No separate permission round trip is needed for task-relevant history.

Filter by project and task metadata before reading message contents. Give delegates the same bounded search scope. Broader unrelated history is outside the task.

## Claude Code — JSONL

    ~/.claude/projects/<slug>/<uuid>.jsonl

`<slug>` is the absolute workspace path with the leading `/` dropped and every `/` turned into `-`, so `/Users/you/proj` becomes `-Users-you-proj`. One JSON object per line, one line per message.

## Codex — JSONL

    ~/.codex/sessions/<YYYY>/<MM>/<DD>/rollout-<timestamp>-<uuid>.jsonl

Partitioned by date, not by workspace. Filter to the workspace by reading each session's opening record.

## T3 Code — SQLite

    ~/.t3/userdata/state.sqlite

Open it read-only. The readable history lives in the `projection_*` tables: `projection_projects`, `projection_threads`, `projection_thread_messages`, `projection_turns`. Scope by project.

## Handling what you find

A transcript is private material. Quote from it into the current session only. Do not copy transcript contents into a repository, a vault, a ticket, or any message that leaves the session. Report what you learned, not what was said.

Transcripts routinely contain pasted credentials. If you encounter one, tell the user which store and which date it is in so they can rotate it. Never echo the secret itself.
