### Opening a PR

File the PR with [File PR](../../file-pr/SKILL.md), which owns the pre-flight diff check, title and description examples, attribution, the secrets check, and the REST fallback. Post any comment through [Leaving PR comments](../../leaving-pr-comments/SKILL.md). Use `gh` for GitHub operations.

Invoked when a playbook produces repository changes for delivery. Read-only investigations, reviews, and status requests end with their findings. Honor an explicit commit-only, push-only, or no-PR request.

**Worktree.** Read [Worktree preferences](../../../rules/worktrees.md). Reuse a suitable existing worktree or create one off main at the configured path. Give concurrent writers separate worktrees and branches. Preserve unrelated or uncommitted work when preparing the checkout.

**Commits.** Commit liberally. Rebase into small, ordered commits before opening PRs. Each commit is a future PR: landable, ordered to tell the story. Amend when the fix belongs in a just-made commit. New commit when separable.

**PRs.** Run `/deslop` from the local catalog over the diff before commit. Run [No comments](../../no-comments/SKILL.md) before review. Write every PR title, PR description, and commit body with `/technical-writing`, then apply `/unslop`. Apply every technical-writing layer except Diátaxis. Use one word for each action, keep articles, and avoid `-ing` when a plain verb works.

**Titles.** Use Conventional Commits in the form `type(scope): subject`. Use `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, or `perf` as the type. Use the changed area, such as `pstack` or `ayvbrg-mode`, as the scope. Keep the subject short and imperative. Name a real symbol when one carries the change. For example, `fix(pstack): retarget opening-a-pr babysit trigger`. Do not add a trailing period.

**Descriptions.** The PR body is a briefing, not the lab notebook. A reviewer who has the diff should learn why the change exists, what is out of scope, and how you proved the change works. The squash commit body is the PR body. If the body would make the squash commit longer than about 40 lines, cut the body.

Use these sections in order. Drop a section when it has nothing to say.

- `## Why`. The problem and approach in one to three short sentences. Do not list SHAs or rebase genealogy. Do not add a "based on main" preamble.
- `## What changed`. One to three short bullets. Name a real symbol or path only when it carries the change. Name both sides of a rename or retarget.
- `## Scope`. Always present. One to three short items on what it covers and what it deliberately leaves out, such as a follow-up or a known gap. No symbols, paths, or file-by-file essay.
- `## Tradeoffs`. Name only rejected alternatives that a reviewer would otherwise ask about. Skip this section when there was no real choice.
- `## Blast Radius`. In one to three sentences, name who or what the change touches and why the change is safe or risky. State the continuing cost if main stays red without the fix.
- `## Verification`. Name each real run path and its outcome. For a performance change, report one primary number with its unit in `before → after` form. Link the arena or swarm directory for the remaining evidence. Do not include sample-size methodology, swarm recitals, or metric tables.

After these sections, attach videos or screenshots when they prove a claim. Do not paste full SHAs, swarm or arena lane recitals, lever-correction essays, file-by-file checklists, or "CLEAN" verdicts. Put these details in a linked artifact. Do not use `## Summary` or `## Test plan` boilerplate. A commit body does not restate its subject.

**GitHub.** Use GitHub CLI (`gh`) for all GitHub operations. In T3, the next tool call after creating, taking over, or pushing a PR is `link_pull_request` with its full URL. Link every affected stack layer. [Autopilot runtime](../references/autopilot-runtime.md#pr-publication-and-waits) owns native PR waits and watch cleanup.

**Size and stacks.** Prefer five narrow PRs to one large PR. A stack is a base-branch chain. The root PR targets trunk. Each child branch rebases onto its parent's exact tip and its PR targets the parent branch. Create a child with `gh pr create --base <parent-branch>`. Retarget an existing child with `gh pr edit <pr> --base <parent-branch>`. Branch from trunk only for independent work. Rebase on trunk before substantial stack work.

**Readiness.** Open every PR ready for review. Never create a draft or use `--draft`. Use `gh pr ready <number>` if the delivery PR is still a draft. Run `gh pr view <number>` before you refer to PR status.

**Babysit.** Opening a PR does not start a babysit. Post the URL and keep building. Finish the phase or stack first. Run a separate babysit pass only when the user asks for one after the whole stack exists. A babysit for each new PR stalls the build and spends checks on commits that later waves restart. Push back when feedback drifts from intent.

A subagent that opens a PR runs `/deslop` and [No comments](../../no-comments/SKILL.md), settles the [Sol loop](../../sol-loop/SKILL.md) step for the same candidate and scope with an agreed APPROVE or its recorded skip, and posts the URL. Then it returns to the parent without babysitting, unless it is an Autopilot-full or Autopilot-stack owner. That owner's brief assigns the babysit loop and is the ask [Babysit](babysit.md) waits for. Outside T3, the owner starts the loop after its code-ready report. In T3, a child reports its PR state and the root uses the native watch route. The rules here and in Babysit that hold babysitting until a whole stack is built do not apply to that owner.
