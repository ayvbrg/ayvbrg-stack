### Review loop

**You own the rounds, the ledger, and the stopping point. Reviewers only review.** The [Review loop](../../review-loop/SKILL.md) skill owns the mechanics. This playbook owns when the loop runs and at what depth.

1. **Decide whether it runs.** Run once per delivered scope, on the verified candidate, before Opening a PR. Record `skip: <reason>` for a prose, comment, or format-only change, for a fully specified one-line edit, and for plain Autopilot delivering this same scope as one PR, whose final loop is this loop. A PR owner under Autopilot-full or Autopilot-stack, a phase published before its plan completes, and an Orchestrate unit owner each run it on their own PR.
2. **Pick the depth.** Use `single` for one owner's change from a task playbook. Use `panel` for multi-ticket, stacked, or cross-repository scope, for security, permissions, auth, data loss, or concurrency, and on the user's request.
3. **Run the loop.** Follow the skill from freeze through stop at that depth. Send accepted fixes to the implementer that wrote the code, resumed through [Delegate](../../delegate/SKILL.md).
4. **Return the verdict.** A pass returns the candidate to the calling playbook for Opening a PR. Any other verdict leaves the calling playbook unfinished. Report the open claim and the evidence or decision it needs.

**Reply:** verdict, depth, rounds, actual reviewers, fixed and declined findings with reasons, diff size before and after, remaining gaps.
