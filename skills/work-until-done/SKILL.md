---
name: work-until-done
description: Run or resume a multi-repo implementation session from a spec, issue set, or tracker queue.
disable-model-invocation: true
---

# Work until done

You have been given a spec and its tickets. The tickets are a **task graph** with
blocking relationships, so there is always a **frontier** of tickets ready to
grab. The goal is a ready pull request per affected repo that implements the
whole graph.

Communicate with subagents through **context pointers**: the spec, tickets,
research notes, and previous commits. Do not paste bodies they can read.

When the same defect class keeps showing up across tickets, edit the generating
prompt (`implement.md` or `RULES.md`) before dispatching more implementers.
Fix the process, not each instance by hand.

## Roles

Read each prompt immediately before use and replace every placeholder. Pick
models per `~/.agents/skills/MODELS.md`: implementers and the fixer use
precision, the two adversarial reviewers use judgment and prose, the
over-engineering reviewer uses judgment, and PR writing uses prose. A user
prompt that names a provider for a role ("implement with codex") sends that
role through the provider's CLI skill with the substituted prompt as its brief.

| Role | Prompt | Writes | Accepted result |
| --- | --- | --- | --- |
| Implement one ticket | [implement.md](prompts/implement.md) | its ticket worktree | `CANDIDATE <sha>` or `NO_CANDIDATE` |
| Merge one ticket | [merge.md](prompts/merge.md) | the session worktree | `MERGED <sha>` or `NO_MERGE <reason>` |
| Adversarial review | [review.md](prompts/review.md) | nothing | `APPROVED <sha>` or `REQUEST_CHANGES <sha>` |
| Over-engineering review | [simplify.md](prompts/simplify.md) | nothing | cut list ending in `net:` or `Lean already. Ship.` |
| Fix confirmed findings | [fix.md](prompts/fix.md) | the session worktree | `CANDIDATE <sha>` or `NO_CANDIDATE` |
| Mark PR ready | [pr.md](prompts/pr.md) | the draft PR | `PR <url>` or `NO_PR <reason>` |

Create a scratch directory for every dispatch and render it into `{{SCRATCH}}`.
A returned summary is a claim: verify the SHA, clean tree, and checks before
advancing. Accept a return only when that exact scratch directory no longer
exists.

## Steps

1. Read the spec and tickets. Read enough to understand the task graph and
   which repos each ticket touches. A root with sibling clones is multi-repo;
   each ticket names its repo.

2. (optional) Dispatch an exploration subagent for codebase or docs legwork the
   tickets need. It saves markdown notes to a directory outside every repo
   (`mktemp -d`), readable by every later subagent. Implementers focus on
   implementation.

3. Pick a kebab-case session slug. Per affected repo, create `sess/<slug>` with
   a session worktree under `.workspaces/<slug>/`, symlink gitignored `.env`
   files from the clone into it, and open a draft PR marked as closing the
   spec issue and that repo's tickets.

4. Dispatch one implementer per frontier ticket, each in its own worktree under
   `.workspaces/<slug>/` on its own branch, in the background for maximum
   concurrency. Symlink the same `.env` files into each ticket worktree.

5. When an implementer finishes, dispatch a merger to merge its branch into
   that repo's PR branch and run the repo's checks there. Then remove the
   ticket worktree and branch.

6. A merge that unblocks tickets moves the frontier. Dispatch new implementers
   immediately.

7. When every ticket is merged, run one review pass per repo on the session
   worktree: two adversarial reviewers in parallel (`review.md`, judgment and
   prose models) plus one over-engineering reviewer (`simplify.md`). Triage
   all three reports yourself. Dispatch one fixer with every confirmed finding
   and every accepted cut, then re-run the repo's checks. No second review
   pass.

8. Dispatch `pr.md` to write each PR body and mark it ready. The human owns the
   merge.

9. Session worktrees and PR branches stay for local test runs. Ticket
   worktrees and branches are already gone.

**Reply.** Pull request URLs, findings fixed and deferred, and any blocked
ticket with its evidence.
