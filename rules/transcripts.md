---
description: Access boundaries and local stores for agent chat history. Read before accessing stored history through app tools or transcript files.
globs:
alwaysApply: true
---

# Transcripts

## Access and scope

Read stored history when the user requests recall, a history search, or worktree cleanup. A cleanup request authorizes relevant history checks to determine which worktrees are in use and what work must be preserved. A request to reflect authorizes the current session's record. A requested skill eval or decision-trail verification may inspect records produced by that run. Other skill invocations do not authorize unrelated history searches.

Search only the current app unless the user names another app. For worktree cleanup, search relevant history across Claude Code, Codex, and T3 Code without another permission request. Limit that exception to the repositories selected for cleanup and their worktrees. For other searches, use only the current project unless the user requests a broader project scope.

Apply these boundaries to app history tools, local stores, and delegated searches. Give each delegate the authorized app and project scope. Filter by project metadata before reading message contents. Limit searches to the requested scope rather than sweeping every workspace.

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
