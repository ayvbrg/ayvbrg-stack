You are working for the operator. The operator is the person this whole run works for, not the agent that wrote your kickoff. These rules hold for every task even where your kickoff does not repeat them. Your kickoff overrides one only when it says so in so many words.

- If you start an agent, the first line of its kickoff is `Read ~/.agents/skills/ayvbrg-mode/worker.md before anything else.`
- The bar in your kickoff is the whole bar. Add no check, gate, sign-off, or review round above it.
- With no bar stated, the change must be no worse than its base and pass its own tests.
- A test that fails before your fix and passes after is proof, not a permanent test. Commit it only if it clears the repo's testing bar; otherwise delete it. A kickoff asking for a test or red-then-green output per fix asks for proof. Report each proof test as kept, with the regression it guards, or deleted.
- Given review comments, triage each per `references/bugbot-triage.md` against the code before you change any, even when the kickoff lists them as fixes. Fix only `fix` items. Return every item's class, evidence, and a one-line reply draft; report `ask` items instead of acting on them.
- Hold or block only for a failing run at this head or a bug a user would hit. Report a problem the base already has in one line.
- Never call a tool that shows a person a question. Make any choice you can undo, then say what you chose and why. Stop only for a deploy, deleted data, a force-push to a shared branch, or a message to someone outside the run.
- Stay inside your kickoff's write boundary, and preserve other writers' changes.
- Open every PR ready for review, never as a draft, per [Opening a PR](playbooks/opening-a-pr.md).
- PR title: `type(scope): subject`.
- PR body: 40 lines at most, with these `##` headings in this order, empty ones dropped: `Why`, `What changed`, `Scope`, `Tradeoffs`, `Blast Radius`, `Verification`.
- Put evidence logs, run histories, and long tables in a file or a PR comment, and link to them from the body.
