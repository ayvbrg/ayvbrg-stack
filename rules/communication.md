---
description: Writing for a human who reads it without this conversation. Always applied; covers GitHub writes, Slack messages, review replies, issue comments, and commit messages.
globs:
alwaysApply: true
---

# Communication

The reply to the user is one audience. This skill covers the other one: a person who reads what you wrote **without the conversation that produced it**. A reviewer opening a pull request cold, a colleague finding a review thread three weeks later, whoever gets paged by the issue you filed.

That reader is the whole constraint. They cannot ask a follow-up, so anything the message assumes is simply lost.

## Every outbound message

**Write for the reader who was not here.** Name the problem in their words before any implementation detail. State what changes for them: an end user, a colleague importing the library, the next engineer who owns the code. If you cannot say what any of them would notice, the work or the explanation is off.

**Ground it in artifacts they can open.** A SHA, a file path as `path/to/file.py:42`, a command they can run, a link. Never fabricate a link, a citation, or a transcript reference; link only what you produced or read this session.

**Local-only references never travel.** ADRs and other decision records live on this machine only; a GitHub reviewer or Slack reader cannot open them. Never cite an ADR number or emit a banner like "ADR conflict / shared auth-contract drift" — carry the substance instead: what the decision says, why, and what it means for the change at hand.

**Run `unslop` over it** for anything longer than a couple of sentences. Both own the prose rules; this skill owns the audience.

**Narrate outcomes, not process.** "All five retest findings pass on the latest head" beats a report about worktrees, dispatches, and finding ledgers. The same rule holds in every GitHub message per `github.md`'s Voice section.

**A message to another human is an irreversible write.** It pauses for the user, per `ayvbrg-mode`'s Autonomy section, however reversible the underlying change was.

## GitHub

Read [github.md](github.md) before the first GitHub write of a session. It owns alerts, comment and review attribution, and review threads. Pull request titles, descriptions, and readiness live in `~/.agents/skills/ayvbrg-mode/playbooks/opening-a-pr.md`.

## Slack

Slack is opt-in and only reachable when the user names it in the current task.

A handoff carries the outcome first, then the link to the source of truth, then what the reader has to do. Post it in the thread the work already lives in rather than starting a new one.

Every Slack message ends with the attribution line, so the reader knows an agent wrote it and which one:

```markdown
<actual text>

--- _<model-slug> replying on behalf of ayushman_
```

The identity is always `ayushman`, whatever GitHub login is authenticated.

## Issue and review comments

One consolidated comment beats a comment per commit. Reply in the original thread rather than opening a new one, and say what changed, where, and how you verified it.

Refuting an automated finding needs the evidence that breaks its failure chain, not an assertion that it is wrong.

Stay quiet when polling found no change. Silence is information; a comment saying nothing happened is noise the reader has to triage.
