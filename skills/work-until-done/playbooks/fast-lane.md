### Fast lane

**You own the only bar this candidate meets. Here the gate is the whole of
review. Run it at full strength and disclose that downstream.**

Read this instead of `review-candidates.md` when the Config block records
`mode: fast`. Use it for an issue candidate and again for an integrated branch.

#### 5. Carry the gate

`mode: fast` removes the reviewers, not the evidence. A candidate reaches a
pull request on the strength of step 4 alone:

- HEAD equals the returned candidate SHA and the tree is clean
- `git rev-list --count <base>..<candidate>` is nonzero
- every pinned `verify` command passes with the worktree as cwd
- no added line weakens a test, and no test was deleted
- every acceptance criterion in the governing issues maps to changed code

A gate finding gets one fixer, dispatched with `../prompts/fix.md` and this
scope's confirmed findings. Gate the returned candidate again.

A scope gets **two** fixer passes here. The reviewed lane spends four because
reviewers keep finding new ground; this lane has one source of findings, so a
third pass means the gate is repeating itself rather than converging.

Mark the scope `gate-clean` when the gate passes. That status travels. It tells
step 6 the candidate may merge, and step 8 that no adversarial review stands
behind it.

Mark it `blocked` when two fixer passes leave the gate failing. Record the
candidate SHA, the failing evidence, and the passes used, then stop that scope.
Residue splitting stays in the reviewed lane, because reducing a scope safely
needs a reviewer to confirm what the reduction left behind.

#### What this lane gives up

Say this plainly in the pull request body rather than letting the reader assume
review happened:

- No independent reviewer read the diff. The acceptance-criteria mapping in the
  gate was made by one agent, unchecked.
- No ledger, convergence table, or refuted-finding history exists for the
  scope.
- Defect classes the repo's standards sources call out on repeat went
  unaudited, beyond whatever the pinned commands catch.

When a gate finding reveals a defect family worth carrying, add its rule to
`SESSION_NOTES.md` exactly as the reviewed lane does. Later implementers and
fixers in this session read it.

**Complete when:** every scope is `gate-clean` with its passing gate evidence
recorded, or `blocked` with its failing evidence and fixer passes recorded.
