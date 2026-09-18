---
name: automate-me
description: "Use when the user wants to create or update a personal mode skill from their working preferences, including changes to an existing mode. Search stored conversations only when they explicitly request recall or a history search."
disable-model-invocation: true
---

# Automate me

A guided flow for turning the user's working conventions into a skill agents will follow. The output is one `-mode` skill tailored to them (e.g. `jay-mode`, `priya-mode`).

This skill gathers preferences, then uses [Writing for agents](../writing-for-agents/SKILL.md) for authoring and [Unslop](../unslop/SKILL.md) for prose.

For a request that also consolidates multiple skills, use [Agent config audit](../ayvbrg-mode/playbooks/agent-config-audit.md) as the primary workflow. This skill supplies preference gathering and the mode draft. The audit owns inventory, cross-file changes, verification, and independent review.

## Flow

### 0. Check for an existing skill

Look recursively for `.agents/skills/**/*-mode/SKILL.md` and `~/.agents/skills/**/*-mode/SKILL.md` matching the user's handle. Mode skills can live in a personal category directory such as `.agents/skills/<handle>/`. Update the existing skill by default. Start fresh when the user requests replacement.

Update mode changes the rest of the flow:
- When a history search is authorized, step 1 searches only history since the skill was last edited (`git log -1 --format=%cI <path>`).
- Step 2 asks what's changed or missing, not what to capture from zero.
- Step 4 edits the existing file in place. Preserve sections the user hasn't contradicted; revise ones with new evidence; add new sections only for genuinely new rules.

### 1. Gather preferences

Start with the conversation context already available in the session. Use the signals below to identify preferences, then continue to step 2. If the user explicitly requests recall or a history search, read the [transcript rule](../../rules/transcripts.md) before retrieving stored history.

For an authorized history search, survey recent conversations within the allowed app and project scope. Use the Automation history miner role in [Delegate roles](../ayvbrg-mode/references/delegates.md) once per history slice and start every miner together. Give each miner the access boundaries. Each returns a short structured list with evidence pointers. Default signals worth hunting:

- Response preferences (length, tone, format, "dumb it down" corrections)
- Delegation habits (subagents, models, specialized workflows, parallelism)
- Verification posture (what "done" means; unit tests vs live repro; reviewers)
- Code and prose discipline (style, principles cited, lint/format tools)
- Process conventions (worktrees, commits, PRs, review/merge tooling)
- Meta preferences (fixing skills mid-task, proposing new ones)

When history was searched, cross-check across slices before elevating a signal. Patterns seen in 2+ slices are high-confidence; lone signals are weak and usually get dropped. With session context alone, confirm inferred preferences in step 2.

### 2. Ask the user directly

Ask about preferences the available context does not establish. Use the current session's structured question tool when available, following its schema and limits. Keep the choices concrete and brief.

Start with one or two broad questions, such as "Which areas matter most?", then follow up on the selected areas. Use multiple selection for category questions only when the tool supports it. Otherwise, use supported choices and let the user name additional categories in text. If no structured tool is available, ask concise questions in chat.

Reuse preferences and approvals already stated in the session. Ask only about material gaps. Stop interviewing when the available answers establish the requested changes.

### 3. Cluster findings

Group the combined signals into sections. Common ones (use only what applies):

- **Response style**: length, tone, format.
- **Autonomy**: how much to do without asking; MCP tool use.
- **Understand first**: which skills to reach for when scoping or investigating a change.
- **Subagents**: default, parallelism, model-to-task, specialized workflows.
- **Prose / code discipline**: principles, lint tools, style guides.
- **Review and verify**: repro posture, verification skills, live-testing tools.
- **Process**: git worktrees, commits, PRs, review/merge tooling.
- **Skills**: skill-authoring habits, fix-the-skill-first, proposing new skills.

Read [ayvbrg-mode](../ayvbrg-mode/SKILL.md) as an example of section structure and rule granularity. This is a reference read, not a skill invocation. Derive the content from the user's preferences rather than copying the example's rules.

### 4. Draft the skill

Run [Writing for agents](../writing-for-agents/SKILL.md) to author the skill. Placement:

- Path: preserve an existing mode skill's category. For a new mode, use `.agents/skills/<handle>/<handle>-mode/SKILL.md` when the repo has an established personal category for that handle; otherwise default to `.agents/skills/<handle>-mode/SKILL.md` in the project (or `~/.agents/skills/<handle>-mode/` if the user prefers a personal skill).
- Handle: the user's first name or chosen identifier.
- Frontmatter `description`: trigger on their name + `/<handle>-mode` + "work in their style", not on generic keywords like "write code" or "review PR".
- Frontmatter formatting: follow [Writing for agents](../writing-for-agents/SKILL.md). Keep `description` as one YAML scalar; quote it or use `description: >-` with indented continuation lines when punctuation or wrapping requires it.
- Frontmatter `disable-model-invocation: true` by default. Mode skills are heavy and opinionated; they should only apply when the user explicitly invokes them (by name or slash command), not auto-trigger on description matching. Opt out only if the user explicitly wants their mode to apply on every turn.

### 5. Iterate on prose

Run [Writing for agents](../writing-for-agents/SKILL.md) and [Unslop](../unslop/SKILL.md). Apply both to every line of agent-facing prose.

Show the draft to the user and incorporate feedback. Continue verification and delivery within the requested update while feedback is pending. Infer routine authoring choices from the stated preferences; ask only about a material preference that remains unknown. Cut ruthlessly; a mode skill is not a manual.

### 6. Land it

Work in a worktree off main. Commit and open a PR so the user can review it. Don't push to main directly.

## Guardrails

- **Separate stated preferences from inferred patterns.** Apply an explicit current preference without requiring repeated examples. Require multiple instances before codifying an inferred habit, and resolve contradictions with the user.
- **Don't be clever.** Restating other skills' contents, inventing metaphors, or writing "poetic" prose for an agent reader is cost without benefit. Keep it operational.
- **Reference, don't inline.** Other skills the user relies on should appear as path references, not pasted excerpts. Same for any principle docs they maintain elsewhere.
- **Keep sections minimal.** Only add a section if the user has a specific, non-default rule there. "Communicate clearly" is not a section. "Short paragraphs. Tables when comparing options. Bullets only when items are genuinely parallel." is.
- **Name conventions generic.** Use "the user" or "the human" in imperatives, not the author's first name. Others may read or adopt the skill.
- **Don't force symmetry.** If a user has no process rules worth writing down, skip the Process section entirely. Sparse is fine; bloated is not.

## Evaluation

A `-mode` skill is subjective output. A benchmark loop is not required for a preference update. Show how the draft reflects the user's choices and accept corrections without making a feedback round a prerequisite for delivery.

Run a description-optimization loop only if the skill's trigger accuracy turns out to be a problem in practice.

## When not to use

- User wants a task-specific skill (not working conventions): [Writing for agents](../writing-for-agents/SKILL.md) alone, no mining required.
- User wants to capture one narrow workflow (e.g. "how I write commit messages"): that's a regular skill, not a mode skill.

## Reference files

- [ayvbrg-mode](../ayvbrg-mode/SKILL.md): example of the output shape, read as reference.
- [Unslop](../unslop/SKILL.md): prose discipline for every line.
- [Writing for agents](../writing-for-agents/SKILL.md): skill authoring process and writing guidelines.
