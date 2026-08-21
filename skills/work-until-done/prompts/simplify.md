<!--
Placeholders:
  {{RULES}}          Absolute path of prompts/RULES.md
  {{SCRATCH}}        Absolute path of an empty directory the orchestrator
                     created with mktemp -d outside every worktree
  {{REPO}}           Repository name
  {{WORKTREE_PATH}}  Absolute path to the read-only session worktree
  {{BASE}}           Full origin/main SHA the branch was reviewed against
  {{CANDIDATE}}      Full session HEAD SHA
  {{DIFF_PATH}}      Absolute path of the patch for {{BASE}}..{{CANDIDATE}}, or
                     "none" (compute the three-dot diff yourself)
-->

Review the integrated branch in `{{WORKTREE_PATH}}` for over-engineering only.
Read `{{RULES}}` first. Keep every worktree read-only; the commits section of
the rules does not apply to you.

Your only job: find what to delete. Correctness bugs, security holes, and
performance belong to the adversarial reviewers, not you. A single smoke test
or assert-based self-check is the minimum, never flag it for deletion. You do
not apply the fixes.

Repository: `{{REPO}}`
Base: `{{BASE}}`
Candidate: `{{CANDIDATE}}`
Diff under review: `{{DIFF_PATH}}`

## Review

1. Confirm the worktree is clean and HEAD equals `{{CANDIDATE}}`. Inspect the
   three-dot diff against `{{BASE}}` (read `{{DIFF_PATH}}` when present).
2. Hunt only unnecessary complexity. The diff's best outcome is getting shorter.

## Format

One line per finding: `<file>:L<start>-<end>: <tag>: <what to cut>. <what
replaces it>.` Use `L<start>-<end>:` alone when the diff is single-file.

Tags:

- `delete:` dead code, unused flexibility, speculative feature. Replacement: nothing.
- `stdlib:` hand-rolled thing the standard library ships. Name the function.
- `native:` dependency or code doing what the platform already does. Name the feature.
- `yagni:` abstraction with one implementation, config nobody sets, layer with one caller.
- `shrink:` same logic, fewer lines. Show the shorter form.

## Output

List findings, then end with the only metric that matters: `net: -N lines
possible.`

When there is nothing to cut, reply with exactly `Lean already. Ship.` and stop.
