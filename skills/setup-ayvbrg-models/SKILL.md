---
name: setup-ayvbrg-models
description: Rewrite the ayvbrg-mode model routing table from each runtime's live catalog. Run once, and again whenever a runtime ships new models.
disable-model-invocation: true
---

# Set up model routing

`~/.agents/skills/MODELS.md` maps four delegate roles to a model per runtime. This
refreshes it against what each runtime actually offers today, so a brief never names a
model that has been retired.

## Steps

1. Read `~/.agents/skills/MODELS.md` and note the current mapping. That is the diff
   target, and any line the user has hand-tuned stays unless its model is gone.
2. List each runtime's catalog. A command that is absent means that runtime is not
   installed, so leave its column untouched rather than emptying it:

   ```bash
   codex debug models
   cursor-agent --list-models
   opencode2 models
   ```

   Claude Code has no list command. Its agent tool accepts `opus`, `sonnet`, `haiku`,
   and `fable`, and `claude --model` also takes a full id.
3. For each runtime, place its four roles from the catalog you just read. **judgment**
   takes the strongest reasoning model, **precision** the strongest instruction-follower,
   **bulk** the fastest, **prose** the one the user prefers for writing. Where the
   catalog does not make the ranking obvious, keep the existing line and say which ones
   you could not rank.
4. Show the user the before and after table. Ask only about the roles you could not rank
   from the catalog, batched into one question.
5. Write the table back into `MODELS.md`, updating the date on the line that says when
   the ids were read. Leave the role definitions and the rest of the file alone.

**Complete when:** every model id in the table appears in the catalog its column names,
the read-on date matches today, and the user has seen the diff.

## Bounds

Names come from a catalog you printed this session. A model you remember rather than
read is a guess, and a retired id fails at spawn time rather than at edit time.

A column where all four roles name one model is a deliberate collapse, usually because
only one provider is authenticated there. Keep it collapsed and confirm the id still
resolves, rather than re-splitting it by role. Ask before splitting one back out.

Roles are fixed. Adding a fifth is a change to `MODELS.md` and to `ayvbrg-mode`'s
Subagents section, not something this skill decides.
