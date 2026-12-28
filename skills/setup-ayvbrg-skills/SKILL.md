---
name: setup-ayvbrg-skills
description: Initialize or repair the local .plans tracker, domain-document locations, and worktree preferences from the workspace and the user's choices.
---

# Set up the agent workspace

Reuse existing configuration and fill missing values from the workspace. Setup is idempotent and runs unattended. A request to change one setting limits the work to that setting and its pointers.

## Resolve the workspace

Read [Plan spec](../plan-spec/SKILL.md) and the workspace's worktree preferences in `docs/agents/worktrees.md`. Inspect existing `.plans/`, `docs/agents/`, root instructions, domain documents, and Git worktrees. An explicit parent workspace or tracker wins. Otherwise use the repository root. Keep existing plans, domain docs, and worktrees in place.

Use these defaults where no choice is recorded:

- Local planning uses `.plans/` at the resolved root. An existing external tracker remains authoritative; local records can hold execution notes without replacing it.
- Domain documents use existing glossary and ADR paths, otherwise root `GLOSSARY.md` and `docs/adr/`. Offer a `GLOSSARY-MAP.md` only when the repo has several [bounded contexts](https://martinfowler.com/bliki/BoundedContext.html). Create domain documents lazily when a real term or decision needs them.
- Worktrees use the host's managed facility. Outside a managed host, use root `.worktrees` with format `{task}-{id}`.

Record inferred defaults as agent choices and report them after setup. Ask only for a consequential preference the workspace and request cannot settle. Existing explicit choices are not questions to ask again.

## Write the requested configuration

For planning setup, run [Initialize local planning](local-planning.md). It preserves records and creates the tracker document. Plan-spec calls that procedure directly when a workspace has no tracker, without domain or worktree setup.

For domain configuration, adapt [the domain template](domain.md) to the selected paths. For worktrees, write [the worktree template](worktrees.md) with resolved values. Preserve unrelated document contents.

Add one `## Agent skills` block to the workspace's `AGENTS.md` for documents that now exist. Link the tracker before plan-record work, domain guidance before specifications or vocabulary changes, and worktree preferences before worktree operations. Point child repositories at the existing canonical configuration instead of copying it.

When the repository lacks a verification skill and setup covers development workflow, offer [Create verification skill](../create-verification-skill/SKILL.md) as a follow-up. This suggestion does not block setup or start a formal-verification program.

## Models

For model setup, edit [the delegation table](../ayvbrg-mode/references/delegates.md) directly. Detect the models and runners this session can dispatch; never write a model you have not confirmed is available. Show every role with its current row, then ask which roles to change, offering the detected models plus `inherit-parent` and `auto`, which run the role on the parent chat model. Panel roles (`arena runners`, `arena cross-judge pool`, `interrogate reviewers`) hold one row per member and run one subagent per member. `arena cross-judge pool` runs one judge from a vendor other than the parent's, so order it by preference. Drop rows for retired roles such as `hardest tasks`, `how explorer`, `how explainer`, `why investigators`, `why synthesizer`, `architect runners`, and the four `reflect` roles. A rerun keeps every row the user changed and reports the rows it replaced.

## Verify

Read generated files and follow their pointers. Check that rerunning setup preserves explicit choices and existing records. Run the local planning checks when that procedure ran. Expand a sample worktree path without creating a worktree. Report configured paths, defaults selected, and any unresolved conflict.
