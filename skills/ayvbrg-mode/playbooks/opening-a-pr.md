# Opening a PR

Invoked at the end of every other playbook.

**Worktree.** Work from a git worktree off main; subagents inherit it. Multiple subagents on the same branch each get their own worktree, or `git fetch && git reset --hard origin/<branch>` between them. Dirty branch with unrelated work: patch out, fresh worktree, apply. Snarled worktree: reset from main, redo minimally.

**Commits.** Commit liberally; rebase into small, ordered commits before opening PRs. Each commit is a future PR: landable, ordered to tell the story. Amend when the fix belongs in a just-made commit; new commit when separable.

**PRs.** Run the **no-comments** skill before review. Run the **technical-writing** skill for every title, description, and commit body. Then run the **unslop** skill. Apply every technical-writing layer except Diátaxis. GitHub alerts, comment attribution, and review threads stay in [`github.md`](../../../rules/github.md).

**Titles.** Inspect the repository instructions, recently merged pull requests, and Git history. Follow the live repository convention. When no convention exists, use Conventional Commits in the form `type(scope): subject`. Use `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, or `perf`. Keep the subject short, imperative, and at most 72 characters. Name a real symbol when one carries the change. Do not add a trailing period.

Prefer the outcome over the mechanism:

```text
BAD  perf(server): negotiate permessage-deflate on the websocket
GOOD perf(server): cut websocket frame size by 70%+ with gzipping
```

Keep the title accurate to the full branch. A pull request title commonly becomes the squash-merge commit subject.

**Descriptions.** Open with the problem from the user's request or originating issue, then state the result. Do not lead with an implementation inventory.

```text
BAD  Removed contextual option builders from every new-thread entry point.
GOOD The new-worktree preference was ignored on existing worktrees. New threads now honor it.
```

Use the repository template when it exists. Otherwise use these sections in order. Drop a section when it is empty.

- `## Why`. State the intent and why this approach fits.
- `## Scope`. State facts from the diff. Name real symbols and paths. Name both sides of a rename or retarget. State what is in and out when the boundary matters. Name each check you ran, its rigor, and its outcome.
- `## Tradeoffs`. State real choices only. Skip this section when there are none. Say who and what the change touches, and why it is safe or risky. If main is red without the fix, name the continuing cost.

After these sections, attach videos or screenshots when they prove a claim. Do not use `## Summary`, `## Test plan`, `## Blast Radius`, or `## Verification` headings. A commit body does not restate its subject.

Include only implementation detail a reviewer needs. Link governing issues, related pull requests, deployment dependencies, migrations, environment changes, flags, and required ordering. Review threads and commits hold finding-level history. Put a real risk near the top in the matching GitHub alert.

Resolve the authenticated login with `gh api user -q .login`. Use the acting model's real identifier and the current harness name. End the description with:

```markdown
> [!NOTE]
> Changes authored by `<model-id>` via `<harness>`.
```

Put the callout directly after the body with one blank line before it.

**Size and stacks.** Prefer five narrow PRs to one large PR. Stack follow-ups with Graphite (`gt`), and keep the ordered stack visible to reviewers. Branch from main only for independent work. Rebase on `main` before substantial stack work.

**Readiness.** Open every PR ready, never as a draft, unless the user explicitly requests a draft. Cloud-agent PR tools default to draft, so set `draft: false` on every PR creation call. If a PR still opens as a draft, run the host's ready command, such as `gh pr ready <number>`. Run `gh pr view <number>` before you refer to PR status.

**Babysit.** Opening a PR does not start a babysit. Post the URL and keep building. Finish the phase or stack first. Run a separate babysit pass only when the user asks for one after the whole stack exists. A babysit for each new PR stalls the build and spends checks on commits that later waves restart. Push back when feedback drifts from intent.

A subagent that opens a PR calls `interrogate` and the **no-comments** skill. It returns the URL and does not babysit.
