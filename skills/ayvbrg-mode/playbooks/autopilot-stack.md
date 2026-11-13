### Autopilot-stack

Build and verify one linear chain of PRs for the user to land. [Autopilot-full](autopilot-full.md) supplies the owner and verification loop; these differences govern topology and delivery. Read [Autopilot runtime](../references/autopilot-runtime.md).

1. **Build without landing.** Owners report STACK-READY instead of merge-ready. A dependent item branches from its parent's branch. Owners build and push their own slices; the root owns rebases and retargeting, including rebases onto trunk.
2. **Keep one topology writer.** Before modifying a branch, collect its owner and establish writer release through Delegate. Fetch the exact intended parent, rebase the child onto it, and set the PR base with `gh pr edit <pr> --base <parent-branch>`. The root PR alone targets trunk. Publish rewritten owned branches with a pinned `--force-with-lease`; an unexpected remote push requires reconciliation. Owners adopt the returned base and resolve conflicts in their own slice.
3. **Verify what changed.** Apply [Autopilot verification](../references/autopilot-verification.md) and Shipping's patch-ID rule link by link. The first completed patch gets a full swarm. Minor fixes and rebases get one fresh verifier. Re-run required checks at every new head.
4. **Review and deliver the completed chain.** After all scoped tickets and changes are integrated and verified, the root runs [Review loop](review-loop.md) at `panel` depth against the assembled chain and any affected repositories, using the original root base rather than only the tip PR's diff. Each link carries its verdict and evidence, and the final whole-scope gate must pass before handoff. Return root and tip links in dependency order. The user owns landing unless a later shipping request changes that scope. Once landing starts, leave the chain with its landing owner except for Shipping's sanctioned post-merge retarget.

Choose full mode for independent PRs requested through merge. Choose stack mode for coupled work or a chain the user wants to land.

**Reply:** stack root and tip, each link's result and checks, and remaining dependencies.
