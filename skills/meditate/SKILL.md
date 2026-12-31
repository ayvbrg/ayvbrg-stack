---
name: meditate
description: Audit a project's memories for stale, duplicate and low-value entries, and propose the edits for approval.
disable-model-invocation: true
---

# Meditate

Audit every entry in `brain/memories/` under [Brain](../brain/SKILL.md). Change nothing until the user approves. A lean brain beats a complete one.

1. **Collect.** Rebuild the index and note what the script prints. List the notes by `reviewed`, oldest first. When the user names an area or a limit, audit only that.
2. **Judge every entry.** Past about 100 KB of notes, give each area to a read-only delegate through [Delegate](../delegate/SKILL.md). Check the claim against the code, config, PR or command it names, then give it the first verdict that fits:
   - **Delete:** it is false or finished, or an agent would get this right without it.
   - **Fix:** part of it is out of date.
   - **Merge:** another entry, doc or skill says the same.
   - **Promote:** a lint, hook, type or test could enforce it.
   - **Keep:** an agent would get this wrong without it, and that is frequent or costly.
   - **Unverified:** you could not reach the evidence. Say what is missing, and keep the entry.
3. **Judge every note.** Split one past about 12 entries. Merge near-duplicate tags. Rewrite a `description` that would not make an agent open the note at the right moment.
4. **Check the project's skills** against the entries that survive. Report each contradiction, and each lesson that belongs in a skill instead.
5. **Present** one table of proposed changes, grouped by verdict, each with its note, the entry in a few words, and the evidence. Give the count of entries kept and unverified. Wait for approval.
6. **Apply** what was approved. Set `reviewed` to today on each note where every entry was checked. Rebuild the index and commit once.

The audit is complete when every entry in scope has a verdict.
