### Opening a PR

**Invoked at the end of every building playbook.** Remote publication needs the user's push, publish, or pull request intent. A commit request stops at the local commit.

1. Read `~/.agents/GITHUB.md` before the first GitHub write. It owns titles, descriptions, alerts, threads, and the attribution callouts.
2. Inspect the working tree and stage only what belongs to this change. Unrelated work stays out, and a secret or an ignored environment file in the diff blocks the push.
3. Run the repository gate for the affected area. The gate output is what you cite in Verification, so run it rather than recalling it.
4. Run the **deslop** skill over the diff. It strips the narrating comments, the defensive branches, and the silencing casts that a delegate leaves behind, before a reviewer has to read them.
5. Rebase into small ordered commits that each end in a check, per **principle-sequence-verifiable-units**. For a bug, the failing repro lands before the fix so the history tells the story.
6. Run the **commit-push** skill. Its commit playbook for a local commit, its publish playbook for a push or pull request.
7. Write the title and description to `GITHUB.md`. It owns the title convention, the description structure, the alert levels, and the Review history format. Inspect recently merged pull requests to find the repository's live convention, which overrides it.
8. Gather what only you can supply. The problem the change solves in the user's words, the gate output for Verification, the real risks, and the links for governing issues, related pull requests, migrations, flags, and required ordering.
9. Run both the **unslop** and **writing-clearly-and-concisely** skills over the title and body before posting.
10. Open it ready rather than draft unless the user asked for a draft. End the description with the attribution callout.
11. Merging needs a separate explicit request. Start **Babysit** only when the user also asked you to monitor it.

**Reply:** the pull request URL as `https://github.com/<owner>/<repo>/pull/<number>`, the head SHA, and the gate output you cited.
