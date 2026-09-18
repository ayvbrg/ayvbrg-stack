---
name: recall
description: "Use only when the user explicitly asks to recall recent work across chats, catch up on previous conversations, or find where they left off. Use session pickup for one specific prior chat and reuse a complete state capsule instead of mining history."
disable-model-invocation: true
---

# Recall

When the user explicitly requests recall, rebuild their recent working context and return a brief account of where things stand and what to do next. Use for "recall my work on X", "catch me up on my previous chats", "what have I been working on", or "where did I leave off". Otherwise use the conversation context already available in the session.

Keep it tight and on-topic. Read only what the in-scope threads need, then stop. The heavy reading fans out to parallel subagents. The main thread keeps only their findings and the final brief.

Your context lives in two records. Your own chat history holds what you did and decided. The shared record holds everything that happened around the same code under other names: the symptoms users keep reporting, the fixes that shipped and got reverted, the errors still firing in prod. That second record is what the **why** skill searches, across source control, the issue tracker, chat and issue channels, long-form docs, and error tracking. A feature with a long bug tail keeps most of its story there, so don't reconstruct it from your transcripts alone.

Before searching stored history, read the [transcript rule](../../rules/transcripts.md) for authorization, app and project scope, and store locations.

1. Classify, then route. One specific prior chat to resume is the `session-pickup` playbook, not this. Turning habits into a durable skill is `automate-me`. A human-readable summary of your work is a different task. Recall loads working context across recent chats before you act. If the user already gave you a full state capsule (paths, branch, the change), use it and skip the mining.
2. Lock the scope before searching. Pin the window ("recent" is a real range, default the last 7 days), the topic if named, and the app and project scope allowed by the transcript rule. State the scope back and pass it to every miner. Never quietly turn "all" into "recent N".
3. Fan out across chat history with the Recall history miner role in `../ayvbrg-mode/references/delegates.md`, one call per corpus slice. Each miner orders chats by real modification time, searches the topic before reading, skips the current chat and obvious noise, and returns one cited block per relevant chat. Keep raw transcripts out of the parent context. For one or two chats, search directly.
4. For a named feature, file, subsystem, or bug, run the **why** skill to search the shared record for current state, failed attempts, and user reports. Run its default investigation beside transcript mining. Use its full source panel only when the user asks for exhaustive coverage.
5. Verify against live state. A transcript or a stale ticket is history, not current truth, so take the PRs, branches, and tickets that the mining and the sweep surfaced and check them with `git` and `gh`. When the answer hinges on what an agent actually did (the tools it ran, files it read, errors it hit), read the full transcript, not just a trimmed local copy.
6. Write the brief to the contract below. Group by thread. Stay on the named topic.

## Output contract

Lead with the capsule, then the thread status, then the problems, then the next move. Deeper detail goes below or gets cut.

- **Capsule.** At most 5 bullets. What this work is and where it stands overall.
- **Threads.** One line each, prefixed with exactly one status tag: `[merged #N]`, `[open PR #N]`, `[in flight <branch>]`, `[verified, uncommitted]`, `[reverted #N]`, or `[planned, not started]`. A thread with no tag is not done yet, so tag it.
- **Problems.** At most 5, the recurring ones. Include the symptoms users keep reporting and any fix that shipped and was reverted, so the next attempt starts where the last one failed.
- **Next move.** The single most useful next action, concrete.

An adjacent feature or ticket stays out unless it blocks this one. When the capsule and thread lines outgrow a screen, cut detail before you cut threads. Run the **unslop** skill for the brief, cite chat findings by UUID and shared-record findings by their source (PR #, ticket ID, chat permalink, error-tracker issue), and sanitize private context before any public output.

**Reply:** the brief, to the contract above.
