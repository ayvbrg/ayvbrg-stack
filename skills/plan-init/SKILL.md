---
name: plan-init
description: Initialize or repair the local .plans tracker and session-record indexes once for a workspace.
---

# Initialize plans

Read [plan-spec](../plan-spec/SKILL.md) and use its workspace-root discovery rule. Run `git status --short --branch` when the root is a Git checkout, and `rg --files --hidden .plans docs/agents -g '*.md' | sort` where those paths exist. If a different tracker is explicitly configured, report that conflict before writing.

Run [setup-ayvbrg-skills](../setup-ayvbrg-skills/SKILL.md). It creates missing state folders, `.plans/README.md`, coordinator and inbox TOCs, `docs/agents/issue-tracker.md`, domain pointer, and root `AGENTS.md` pointer; it preserves existing records. Check those files after setup with `test -f .plans/README.md`, `test -f .plans/coordinators/workspace.md`, `test -f .plans/inbox/workspace.md`, and `test -f docs/agents/issue-tracker.md`. Require both `workspace.md` files to index records without duplicating their state. Run `rg --files --hidden .plans -g 'plan.md' | sort` to ensure every existing plan is in a `<slug-id>` folder and linked from the index.

Return the tracker root and any legacy records needing a deliberate migration. Initialization creates no plan or worker and commits nothing.
