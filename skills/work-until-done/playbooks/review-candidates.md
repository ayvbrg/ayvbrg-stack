### Review candidates

**You own the verdict loop. Keep review independent, retain its history, and
stop fixes when the evidence stops converging.**

#### 5. Review the candidate

Two independent reviewers, then one fixer, repeated until a round confirms no
Critical. The implementer never reviews its own work and a reviewer never fixes
it. Use this step for an issue candidate and later for an integrated branch.

Both reviewers run the same full-spectrum brief. Their divergence comes from
independence, so give them identical inputs and let triage merge what both
found.

The reviewer prompt runs `code-review` against the Config block's standards
sources, and those sources own severity, evidence, and disposition. This skill
adds one gate: only a confirmed Critical blocks a candidate. Record confirmed
Warnings in state and carry them into the pull request body.

Rounds come in two kinds. A **full** round reviews `<base>..<candidate>`. A
**delta** round reviews `<previous-candidate>..<candidate>`, where the previous
candidate is the SHA the last completed round reviewed, and uses the ledger
for everything older. Round 1 is full. Every later round is delta. A delta
round that confirms no Critical does not approve: it triggers one full round
against the same SHA, and that full round's verdict stands. Fixers change a
few hundred lines of a multi-thousand-line candidate, so re-reading the whole
candidate every round is where reviewer tokens went.

Each round runs against the current candidate SHA:

1. Confirm the worktree HEAD is the candidate SHA and the tree is clean. Record
   the full base and candidate SHAs and
   `git diff --shortstat <base>..<candidate>`. Write the diff the round
   reviews to `.workspaces/<slug>/inputs/diff-<repo>-<from7>..<to7>.patch`
   with `git diff --no-ext-diff <from>..<to>`, where `<from>` is the base for a
   full round and the previous candidate for a delta round.
2. Dispatch two fresh reviewers with `../prompts/review.md`. Give each the
   read-only worktree path, the inputs paths for standards, governing issues,
   and parent specs, the patch path from step 1, the previous candidate SHA or
   `none`, related candidate paths and SHAs from the same issue or dependency,
   and the review ledger through the last completed round. Withhold the
   implementer's report, plan, current-round sibling report, and verification
   evidence. Accept a verdict only when it names the candidate SHA.
3. Triage both reports yourself. Settle provenance first with
   `git diff <base>..<candidate> -- <file>`. A finding starts at a changed cause
   and ends at a wrong outcome. Unchanged code may prove its trigger or impact;
   a defect present at base belongs to its own ticket. Reproduce against the
   current seam. Add every report to the ledger before triage. Merge duplicates
   by failure chain, preserve the first finding block and all reporters, then
   record each disposition and its evidence.
4. Dispatch one fresh fixer with `../prompts/fix.md` carrying this round's
   confirmed Criticals and `{{COMMIT_PREFIX}}` from the Config block. Gate its SHA
   through step 4, then start the next round. Record the fixer's result and SHA
   against each ledger ID before dispatching the next reviewers.
5. Add the round to the convergence table with Critical count, Warning count,
   and shortstat.

A full round with no confirmed Critical approves the scope. Every round gets
two fresh reviewers against its diff.

#### Convergence

Read the convergence table before every fixer. Compare each post-fix review
with the review immediately before its fixer. The loop has stopped converging
when either condition holds across two successive fix-review transitions:

- Each transition confirms a Critical introduced by its fixer.
- Each transition leaves the Critical count unchanged or higher.

Stop fixing and split the residue.

A scope gets `fixer_cap` ordinary fixer passes across gates and reviews; the
Config block records it, default two. After the last pass, run its gate and,
if the gate passes, one last review. A blocking result sends the scope to
residue splitting. Only the user may raise the cap, only to a stated integer,
and only before step 3. "Unlimited", "until clean", and "only Critical gates"
are not values: the session that ran on them spent 29 review rounds on five
issues, with three scopes holding a flat Critical count for three or more
rounds. Ask for the number, record it, and stop at it. The convergence rule
above is not overridable.

#### Split the residue

A scope reaches this when convergence stops or fixer passes run out. Publish a
verified subset only after removing the residue:

1. Name the verified core with the acceptance criteria it meets and the checks
   that keep them met.
2. Name the residue with every open Critical and every case the rounds found
   out of reach.
3. Dispatch one `scope reduction` fixer with `../prompts/fix.md`. It may remove
   residue and restore base behavior. It may not implement another design.
   This pass does not renew the ordinary fixer budget.
4. Gate and review the reduced candidate once. Any remaining Critical blocks
   the scope.
5. Open one follow-up issue in the affected repo with the omitted residue,
   reproducers, and rounds that produced it. Link it from the scope issue.
6. Report the verified core, omitted residue, follow-up issue, rounds used, and
   convergence table. Merging the reduced scope needs user approval.

Mark the scope `split` after the reduced candidate passes its gate and review
and the user approves it. Carry the omitted residue and follow-up issue into
the pull request body. A published candidate never contains an open Critical.

Mark the scope `blocked` when no verified subset exists or reduction leaves a
Critical. Record the candidate SHA, open findings, reproducers, verification
output, and rounds used, then stop that scope.

#### Scheduling

Review candidates as slots open. Step 6 merges a batch only once every scope in
that batch is approved or split, and a scope in a later batch starts only after
the prerequisite it depends on is merged.

Complete step 5 when the scope is approved or its residue is split with user
approval. A blocked scope leaves a checkable blocker in `STATE.md`.

**Complete when:** each scope is approved, split with user approval, or blocked
with its ledger, reproducers, and verification evidence recorded.
