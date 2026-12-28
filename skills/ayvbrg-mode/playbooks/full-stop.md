### Full-stop

**Before any other action, read [full-send.md](full-send.md) in full and copy its steps 1–12 into your todolist or checklist**, replacing step 9's merge with step 1 below. This file is only the no-merge delta on `full-send.md`; do not treat it as a standalone playbook or start task work until `full-send.md` is loaded.

1. **In place of step 9's merge, stop at verified.** Stop when the integration PR is verified and green at its current head, then hand it to the operator. After the handoff, nobody pushes without the operator's go. Every audit loop tick prompt names `playbooks/full-stop.md`, so each tick sees the no-merge rule.

#### No merging

You may commit, push, rebase, fix conflicts, and use `--force-with-lease` on this task's branch. Never merge, enable auto-merge, enter a merge queue, push to the default branch, bypass branch protection, or delegate those actions.

Disable existing auto-merge and remove the PR from any merge queue before work begins; check again before each push. Report these changes. If you cannot prevent automatic merging, report the blocker before proceeding.

#### WIP on pushback

If the integration PR is open and the user disagrees with the approach, asks for changes, flags an issue, or questions the diff, mark it as WIP before you investigate, edit code, or reply:

1. If the PR is already merged or closed, stop and report that.
2. Convert the PR to a draft with `gh pr ready --undo` and prefix its title with `WIP:`, unless either is already done. If the conversion fails, still add the prefix and warn the user that the PR is mergeable.
3. Confirm that auto-merge is off and the PR is not in a merge queue.

Pushback is the operator's go for the changes it asks for. Once it is resolved and the commits are pushed, remove the prefix and run `gh pr ready`, so CI and review bots run on the new head before you stop at verified again. If you hand back with an open question or unresolved pushback, leave the PR as a `WIP:` draft. Report each change of state.

**Reply:** catch the operator up per the **ketchup** skill, listing the integration PR and its verdict in place of what merged.
