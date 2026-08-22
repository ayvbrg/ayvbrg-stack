---
description: Writing for a human who reads it without this conversation. Fires before any GitHub write, Slack message, review reply, issue comment, or commit message.
globs:
alwaysApply: false
---

# Communication

The reply to the user is one audience. This skill covers the other one: a person who reads what you wrote **without the conversation that produced it**. A reviewer opening a pull request cold, a colleague finding a review thread three weeks later, whoever gets paged by the issue you filed.

That reader is the whole constraint. They cannot ask a follow-up, so anything the message assumes is simply lost.

## Every outbound message

**Write for the reader who was not here.** Name the problem in their words before any implementation detail. State what changes for them: an end user, a colleague importing the library, the next engineer who owns the code. If you cannot say what any of them would notice, the work or the explanation is off.

**Ground it in artifacts they can open.** A SHA, a file path as `path/to/file.py:42`, a command they can run, a link. Never fabricate a link, a citation, or a transcript reference; link only what you produced or read this session.

**Run `unslop` over it**, and `writing-clearly-and-concisely` on top for anything longer than a couple of sentences. Both own the prose rules; this skill owns the audience.

**A message to another human is an irreversible write.** It pauses for the user, per `ayvbrg-mode`'s Autonomy section, however reversible the underlying change was.

## GitHub

Read [github.md](github.md) before the first GitHub write of a session. It owns alerts, the attribution callouts, pull request titles and descriptions, and review threads.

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
