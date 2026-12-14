---
name: takeover
description: Take over and finish existing work. Use when the user asks to take over a PR, branch, or agent thread, or requests a takeover.
---

# Takeover

Own finishing the original goal while preserving the original contributors' credit. Judge the inherited implementation on its merits, not because another agent built it.

1. **Read** the source PR, branch, or thread, including review findings and the user's later corrections. Resolve the handoff to the actual code, the current head, and any uncommitted work; the handoff is context, not proof.
2. **Branch.** For a replacement PR, import the original commits onto a new branch and add your fixes as separate commits. Keep Git authorship and existing co-author trailers through this and every later rebase. An explicitly requested in-place or stacked continuation replaces this. Leave unrelated work and the original PR untouched without authorization.
3. **Modernize** the continuation with `modernize` against its intended base and current architecture. Rework only what finishing the same goal needs, and simplify without dropping intended behavior or surfaces. Recheck the source PR; it may have improved while you worked.
4. **Verify** the original failure and realistic workflows yourself, following repository guidance and permissions. Green mocked tests do not prove the user experience works. Note what remains unverified.
5. **Credit.** Confirm authorship and trailers survived. Credit the original contributors in the PR description and link the original PR when there is one. When the work will be squashed, carry human author and co-author credit into the merge commit, using verified identities rather than guessed emails. Model attribution never substitutes for contributor credit.
6. **File** or update the PR with `file-pr` when the requested finish includes one, and reply with `leaving-pr-comments`. Merge or close the original PR only when authorized.

Done when you report what you inherited, what you changed, how you verified it, how credit was preserved, and any remaining decision.
