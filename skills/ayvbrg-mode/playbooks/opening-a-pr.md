### Opening a PR

Invoked when a playbook produces repository changes for delivery. Read-only work ends with its findings. Honor an explicit commit-only, push-only, or no-PR request.

**Worktree.** Work in a worktree off trunk per [Worktree preferences](../../../rules/worktrees.md): one per concurrent writer, with unrelated and uncommitted work preserved.

**Commits.** Run `/deslop` over the diff before each commit. Commit liberally, then rebase into small, ordered, landable commits; each is a future PR, ordered to tell the story. Amend a fix into the commit it belongs to; make a new commit when it is separable. Write the subject in the PR title form from [File PR](../../file-pr/SKILL.md#title-and-body), and the body with `/technical-writing`, then `/unslop`. The body adds what the subject leaves out.

**Stacks.** Prefer five narrow PRs to one large one. Stack dependent work by base branch, each child rebased onto its parent's exact tip; branch from trunk only for independent work, and rebase on trunk before substantial stack work.

**File.** Run [File PR](../../file-pr/SKILL.md) for each PR: it writes the title and body, opens the PR ready, and links it. In the body's `## Scope`, report the net lines of code that `net-loc` measures from the diff against the base. It leaves out tests, comments, docstrings, notebooks, and docs. Report the number without gating on it. `install.sh` installs `net-loc`. Without it, run `uvx --from 'git+https://github.com/ayvbrg/ayvbrg-stack#subdirectory=tools/ayvbrg-tools' net-loc`.

**Babysit.** Opening a PR does not start a babysit; [Babysit](babysit.md) says when one runs. A subagent that opens a PR posts the URL and returns to the parent.
