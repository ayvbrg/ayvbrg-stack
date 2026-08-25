### Opening a PR

**Invoked at the end of every building playbook.** Remote publication needs the user's push, publish, or pull request intent. A commit request stops at the local commit.

1. Read `~/.agents/rules/github.md` before the first GitHub write. It owns titles, descriptions, alerts, threads, and the attribution callouts.
2. Inspect the working tree and stage only what belongs to this change. Unrelated work stays out, and a secret or an ignored environment file in the diff blocks the push.
3. Run the repository gate for the affected area. The gate output is what you cite in Verification, so run it rather than recalling it.
4. Call the Skill tool with `deslop` and run it over the diff. It strips the narrating comments, the defensive branches, and the silencing casts that a delegate leaves behind, before a reviewer has to read them.
5. Rebase into small ordered commits that each end in a check, per **principle-sequence-verifiable-units**. For a bug, the failing repro lands before the fix so the history tells the story. Capture `git rev-parse origin/<head>^{tree}` before the rebase and compare it against `git rev-parse HEAD^{tree}` after: an unchanged tree hash is the proof the rewrite moved no code. A noisy history or a diff a reviewer cannot enter calls the Skill tool with `make-pr-easy-to-review`, which owns the grouping order and that check.
6. Gather what only you can supply. The problem the change solves in the user's words, the gate output for Verification, the real risks, and the links for governing issues, related pull requests, migrations, flags, and required ordering.
7. Draft the title and body per `~/.agents/rules/communication.md`, then inspect recently merged pull requests. The repository's live convention overrides the global one.
8. Call the Skill tool with `unslop` and `writing-clearly-and-concisely` and run both over the title and body.
9. Call the Skill tool with `commit-push` and pass the drafted title and body. Use its commit playbook for a local commit and its publish playbook for a push or pull request. Open a non-draft pull request unless the user asked for a draft, and end its body with the attribution callout.
10. Merging needs a separate explicit request. Start **Babysit** only when the user also asked you to monitor it.

**Reply.** The pull request URL as `https://github.com/<owner>/<repo>/pull/<number>`, the head SHA, and the gate output you cited.
