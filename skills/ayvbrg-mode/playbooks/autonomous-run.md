### Autonomous run

**A queue of issues driven to reviewed pull requests without stopping.** "Run until done", "implement all the child issues", "I'm going to bed, trust it when I'm back".

The **work-until-done** skill owns this workflow end to end. This playbook is how you enter it and what you stay honest about while it runs.

1. Confirm the scope before the first worktree. Which issues, which repos, and the standing decisions that mean you never have to stop and ask. Missing any of these turns a long run into a stalled one.
2. Run the **work-until-done** skill. Its config step resolves this repo's tracker, labels, standards, and gate commands into a Config block that every later step reads instead of guessing.
3. Pick the review mode from that skill's Modes table and record it in `STATE.md` at step 0. A resume reads the recorded mode, so it cannot silently change what a candidate passed through.
4. Read each phase's playbook in full at that phase, and keep the later ones out of context until their turn. A shorter bespoke plan in place of a playbook is the failure this rule exists for.
5. Give every concurrent writer its own worktree under `.workspaces/<slug>/`, per **principle-separate-before-serializing-shared-state**. The anchoring checkout stays untouched.
6. Keep the decision trail through the **show-me-your-work** skill, a row per candidate and per decision. That trail is what makes an unattended run auditable when you come back to it.
7. Treat every returned summary as a claim. Verify the real SHA, the diff, the gate output, and the published artifact before advancing, per **principle-prove-it-works**.
8. Record a real blocker with its evidence rather than spinning on it. "Do not stop" extends persistence toward the same done predicate. It grants no authority to deploy, merge, delete, or babysit.
9. Finish at ready pull requests, one per affected repo, issues linked back. Publication ends the session and the merge belongs to a human.

**Reply:** the completion report from `work-until-done/playbooks/open-prs.md`. Result first, one pull request URL per repo, the mode each candidate passed through, real blockers with their evidence, and only evidence from this session.
