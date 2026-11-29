### Full-stop

**Before any other action, read [full-send.md](full-send.md) in full and copy its steps 1–12 into your todolist or checklist**, replacing step 9's merge with step 1 below. This file is only the no-merge delta on `full-send.md`; do not treat it as a standalone playbook or start task work until `full-send.md` is loaded.

1. **In place of step 9's merge, stop at verified.** Stop when the integration PR is verified and green at its current head, then hand it to the operator. After the handoff, nobody pushes without the operator's go. Every audit loop tick prompt names `playbooks/full-stop.md`, so each tick sees the no-merge rule.

#### No merging

You may commit, push, rebase, fix conflicts, and use `--force-with-lease` on this task's branch. Never merge, enable auto-merge, enter a merge queue, push to the default branch, bypass branch protection, or delegate those actions.

Disable existing auto-merge and remove the PR from any merge queue before work begins; check again before each push. Report these changes. If you cannot prevent automatic merging, report the blocker before proceeding.

**Reply:** catch the operator up per the **ketchup** skill, listing the integration PR and its verdict in place of what merged.
