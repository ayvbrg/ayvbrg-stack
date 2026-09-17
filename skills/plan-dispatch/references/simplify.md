# Simplification brief

Fill the repository, worktree, task-rules path, base, candidate, diff path, and scratch path. Use `none` for an absent diff file or scratch directory. Scratch: `{{SCRATCH}}`

Review the integrated branch in `{{WORKTREE_PATH}}` and propose simplifications that preserve behavior and scope. Read `{{RULES}}` first.

Keep the candidate read-only. Verify its commit and clean worktree, or its frozen snapshot manifest, then inspect the supplied diff from `{{BASE}}`. Return `REVIEW_BLOCKED <reason>` if the candidate is unavailable or changes during review.

Your only job: find what to delete. Correctness, security, and performance belong to the adversarial reviewers. A single smoke test or assert-based self-check is the minimum, never a cut. List the cuts; the fixer applies them.

Repository: `{{REPO}}` Base: `{{BASE}}` Candidate: `{{CANDIDATE}}` Diff under review: `{{DIFF_PATH}}`

## Review

1. Hunt only unnecessary complexity. The diff's best outcome is getting shorter.

## Format

One line per finding: `<file>:L<start>-<end>: <tag>: <what to cut>. <what replaces it>.` Use `L<start>-<end>:` alone when the diff is single-file.

Tags:

- `delete:` dead code, unused flexibility, speculative feature. Replacement: nothing.
- `stdlib:` hand-rolled thing the standard library ships. Name the function.
- `native:` dependency or code doing what the platform already does. Name the feature.
- `yagni:` abstraction with one implementation, config nobody sets, layer with one caller.
- `shrink:` same logic, fewer lines. Show the shorter form.

## Output

List findings, then end with `net: -N lines possible.`

When there is nothing to cut, reply with exactly `Lean already. Ship.` and stop.
