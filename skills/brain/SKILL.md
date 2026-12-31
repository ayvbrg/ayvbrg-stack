---
name: brain
description: "Brain: a project's memories and plans, kept in brain/. Use to recall what earlier sessions learned, to save a correction, preference or fact the user would otherwise repeat, to correct or forget one, and to set up a brain in a project."
---

# Brain

`brain/memories/` holds what agents have learned. `brain/plans/` holds planned work, which [Ayvbrg plan](../ayvbrg-plan/SKILL.md) owns. A project's brain is the nearest `brain/index.md` at or above the working directory, so a task worktree uses the brain of the workspace around it. When there is none and the user wants one, follow [setup](references/setup.md).

## Recall

1. Read `brain/index.md`, unless a hook already put it in your context. Open every note whose description matches the task.
2. Search the rest with `rg -n -i -- '<term>' brain/memories`.
3. Treat an entry as evidence. The user's current words and what you can verify now outrank it. Check a fact that can change against its source.
4. In your reply, name each entry that changed a decision and the note that holds it.

## Save

Save a correction, preference, decision or fact when it comes up in authorized work, without waiting for "remember this". Skip what is cheap to look up or matters only to this session.

1. **Pick its home.** Take the first that fits:
   - A lint, hook, type or test could enforce it: write that check, and save no memory.
   - It matters only to one plan: add it to the `## Log` of that plan's `spec.md`.
   - It is a procedure or an architecture decision: edit the doc that owns it.
   - You would put it in the prompt for a different task: save it as a memory.
2. **Write** it into the note that covers the topic. Extend or correct an entry that already says it. Create a note only when none fits, and split a note that passes about 12 entries.
3. **Rebuild the index** with `uv run ~/.agents/skills/brain/scripts/brain_index.py brain`, and fix what it prints. Silence means the brain is valid.
4. **Commit** only the files you changed, the index included: `git add -- <paths> && git commit --only -m "docs(brain): <what changed>" -- <paths>`. Leave other writers' changes as they are.
5. **Tell the user** which entry you saved, corrected or removed, and in which note.

To forget something, delete the entry and every copy of it. Credentials, tokens, account data and `.env` values stay out of the brain; save the lesson without them.

## Notes

A note is `brain/memories/<area>/<topic>.md`. Its lowercase, hyphenated name says what is inside, and no other note shares it.

```markdown
---
type: Memory
description: Load before changing code that charges, refunds or locks credits.
tags: [credits, database]
reviewed: 2026-12-31
---

# Money locks and replay

- Before proposing a lock, confirm its key matches the protected row's. [source: <link>; added: 2026-11-14]
- Retries reuse the usage ID; see [[memories/billing/retry-rules]]. [source: <link>; added: 2026-11-20]
```

- `description` is one short line that starts "Load before" or "Load when" and names the actions that should open the note.
- `tags` connect notes across areas. Reuse a tag the brain already has.
- `reviewed` is the date someone last checked every entry against its source.
- An entry is one line that ends with one source link and its date. The source is the session, PR or page where you learned it. Label an inference as one.
- Link inside the brain with the full path from `brain/`: `[[memories/billing/retry-rules]]`. Link anything outside it with a relative Markdown link.
- `index.md` is generated. To change a line there, change the note's `description`.
