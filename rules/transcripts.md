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

    ~/.t3/userdata/statev2.sqlite

Open it read-only and scope by `project_id` from `projection_projects`. Threads are in `orchestration_v2_projection_threads`; a delegate's parent is `payload_json` `$.lineage.parentThreadId`. Messages are in `orchestration_v2_projection_messages`, with the text at `payload_json` `$.text`. The messages table holds no tool-call payloads.

To read one thread, call `t3_thread_read` with its ID, the part of a `t3-thread://` link after the last `/`. It returns the newest messages first. Page back with `beforePosition`, and pass `view: "activity"` to see the tool calls. Query the database to search many threads, or when the T3 tools are missing.

A `user` role does not mean a person wrote it. A person's message has `$.createdBy` set to `user` and no `$.scheduledTaskId`; delegate briefs and launch prompts have `createdBy` set to `agent`. T3 runs Claude Code and Codex, so its threads also appear in their stores. A Claude file from T3 has `entrypoint` set to `t3-code`. Read the T3 copy, and don't count the session twice.

The sibling `state.sqlite` is the pre-v2 store: read it only for threads older than October 2026.

## Handling what you find

A transcript is private material. Quote from it into the current session only. Do not copy transcript contents into a repository, a vault, a ticket, or any message that leaves the session. Report what you learned, not what was said.

Transcripts routinely contain pasted credentials. If you encounter one, tell the user which store and which date it is in so they can rotate it. Never echo the secret itself.
