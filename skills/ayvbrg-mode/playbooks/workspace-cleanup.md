### Workspace cleanup

**Reclaiming worktrees, session branches, and `.workspaces`.** "Clean up the worktrees", "delete the branches from that session", "remove the stale ones", "what's using my disk".

Deletion is the one thing here you cannot undo. The rule is inventory first, classify second, delete third, and never in one pass.

1. Inventory before you touch anything. `git worktree list` per repo, the branches and their upstreams, and the `.workspaces` and `.worktrees` directories. Report sizes so the user can see what the reclaim is worth.
   The vault's local cleanup rules define its disposable clone cache and the evidence that makes each clone recreatable. Load them by calling the Skill tool with `research` before classifying research clones.
2. Classify each entry and show the classification before deleting.
   - **Safe.** Merged into its base.
   - **Unsafe.** Unmerged commits, uncommitted changes, stashes, untracked files that are not build output, or an open pull request still pointing at the branch.
   - **Unknown.** Anything you could not resolve. Unknown is treated as unsafe.
3. Check for unpushed commits explicitly rather than trusting the merge status. A branch whose pull request merged as a squash still reads as unmerged, and a branch with commits that never left the machine reads as ordinary.
4. Ask once, with the classified list, before deleting anything unsafe or unknown. This is the irreversible action that earns the pause even under a "don't stop" session.
5. Delete safe entries. Remove the worktree first, then the branch, then prune. A branch deleted while its worktree still exists leaves the repository in a state that confuses the next run.
6. Say what the deletion cost. A session's work removed is a real loss even when the user asked for it, so name the branches that carried commits and where those commits landed.
7. Verify the reclaim. Re-run the inventory and report what remains and why.

A session that claimed tracker issues releases those claim labels as part of cleanup, and one abandoned before publication leaves one attributed explanation on each issue.

**Reply.** What you removed, what you kept and why, the space reclaimed, and anything you could not classify.
