# Opening a PR

Invoked when repository changes are complete. Verify, commit, push, and create or update a ready GitHub PR without asking for Git approval. Follow [Repository delivery and authorization](../../../rules/authorization.md) for scope, explicit stopping points, and the user-owned merge boundary.

**Worktree.** Inspect the checkout before switching workers or repairing Git state. Preserve local changes and unpublished commits. Prefer an isolated worktree when the current checkout contains unrelated work. Give concurrent workers separate worktrees. Reset only when the work being discarded is confirmed disposable within the authorized task scope.

**Commits.** Commit liberally; rebase into small, ordered commits before opening PRs. Each commit is a future PR: landable, ordered to tell the story. Amend when the fix belongs in a just-made commit; new commit when separable. The [commit workflow](../../commit-push/playbooks/commit.md) owns cleanup and commit-message preparation.

**PRs.** Run [make-pr-easy-to-review](../../make-pr-easy-to-review/SKILL.md) on the task's changes before submitting them for review, or reuse its completed pass for an unchanged target. It owns cleanup and calls [no-comments](../../no-comments/SKILL.md), including for documentation and configuration changes. Run [technical-writing](../../technical-writing/SKILL.md) for every PR title and description. Then run [unslop](../../unslop/SKILL.md). Apply every technical-writing layer except Diátaxis. GitHub alerts, comment attribution, and review threads stay in [GitHub](../../../rules/github.md).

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

**Size and stacks.** Prefer small, focused PRs split at coherent review boundaries. Use GitHub native stacks for dependent changes. The root branch builds on the intended trunk and its PR targets that trunk. Each child branch builds on its parent's current tip and its PR targets that parent branch. Branch independent work from the intended trunk.

Before substantial stack work, refresh the trunk and inspect the current branch order and parent tips. Rebase the root onto the trunk when needed, then rebase affected children onto their updated parents in dependency order. When a parent changes, update its descendants in the same order, preserving each layer's own commits. Verify the resulting parent tips and PR bases before publication.

Publish the PRs needed to deliver the task, updating existing PRs for the same work. Before using `gh stack submit`, identify every branch and PR it will affect: the command pushes branches, creates PRs, and updates their bases and stack membership. Keep that full affected set within the task scope under [Authorization](../../../rules/authorization.md). Preserve unrelated layers. Check the installed command's `--help` and the [GitHub stack command reference](https://docs.github.com/en/pull-requests/reference/stacked-prs-cli-commands). After publication, verify the PR bases and native stack membership on GitHub, and link the ordered stack for reviewers.

**Readiness.** Open every PR ready, never as a draft, unless the user explicitly requests a draft. Cloud-agent PR tools default to draft, so set `draft: false` on every PR creation call. If a PR still opens as a draft, run the host's ready command, such as `gh pr ready <number>`. Run `gh pr view <number>` before you refer to PR status.

**Babysit.** Opening a PR does not start a babysit. Post the URL and keep building. Finish the phase or stack first. Run a separate babysit pass only when the user asks for one after the whole stack exists. A babysit for each new PR stalls the build and spends checks on commits that later waves restart. Push back when feedback drifts from intent.

Before assigning PR publication to a subagent, the parent completes the cleanup pass above, inspects the candidate, and verifies the changes. Give the publishing leaf the verified candidate, cleanup and verification results, any review results required by the calling workflow, and the authorized branch and PR targets. It follows the publication requirements above and returns the URL and published head. If publication requires a change to the verified candidate, return that change to the parent for inspection and verification before publishing. Revisit any required review affected by that change under the calling workflow's rules. Delegating publication does not itself activate [Interrogate](../../interrogate/SKILL.md#activation-boundary). The parent owns all further dispatch. The publishing leaf does not babysit.
