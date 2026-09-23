---
name: plan-init
description: Initialize or repair the local .plans tracker and coordinator files once for a repository.
---

# Initialize plans

Read [plan-spec](../plan-spec/SKILL.md). Run `git rev-parse --show-toplevel`, `git status --short --branch`, and `rg --files --hidden .plans docs/agents -g '*.md' | sort` where those paths exist. If a different tracker is explicitly configured, report that conflict before writing.

Run [setup-ayvbrg-skills](../setup-ayvbrg-skills/SKILL.md). It creates the state folders, `.plans/README.md`, workspace coordinator note and inbox, `docs/agents/issue-tracker.md`, domain pointer, and root `AGENTS.md` pointer; it preserves existing files. Check those files after setup with `test -f .plans/README.md`, `test -f .plans/coordinators/workspace.md`, `test -f .plans/inbox/workspace.md`, and `test -f docs/agents/issue-tracker.md`. Run `rg --files --hidden .plans -g 'plan.md' | sort` to ensure every existing plan is in a `<slug-id>` folder and linked from the index.

Return the tracker root and any legacy records needing a deliberate migration. Initialization creates no plan or worker and commits nothing.
