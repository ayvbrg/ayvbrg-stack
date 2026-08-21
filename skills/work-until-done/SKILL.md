---
name: work-until-done
description: Run or resume a multi-repo implementation session from a spec, issue set, or tracker queue.
disable-model-invocation: true
---

# Work until done

Give this skill a spec, a set of issues, or the tracker queue. It plans scopes,
implements each scope in its own worktree, merges gated work, reviews each
finished repo once, and publishes.

Done is a verified, non-draft pull request for every affected repo, with each
issue linked to its pull request. A root without a remote host stops at the
integration branch and completion report. The human owns the merge.

Read [config.md](config.md) before step 1. It records the tracker, labels,
standards, and verification commands in the `STATE.md` Config block. Later
steps use that block as their source of truth.

## Inputs

- Issue refs or URLs. Each becomes one scope per repo it touches.
- A spec file path or URL. The planner splits it into scopes with their own
  acceptance criteria. No tracker claims are made.
- Nothing. Query the queue from the Config block. Confirm the selected issues
  with the user before claiming them.

## Non-negotiables

- One session uses one kebab-case slug and `.workspaces/<slug>/STATE.md`.
- Each affected repo gets `sess/<slug>`. Each scope gets
  `sess/<slug>-<scope-id>`. Scope branches stay local.
- Every edit lands in a session worktree under `.workspaces/<slug>/`. The
  checkout those worktrees anchor to stays untouched. Provisioned env links are
  read-only.
- One writer owns each worktree. Independent worktrees run in parallel;
  dependencies and shared writes serialize.
- The orchestrator owns claims, state, provisioning, gates, triage, merges,
  publication, and the final report.
- Every session commit subject is `RALPH: <type>(<scope>): <summary>` within
  72 characters. Pull request titles omit the prefix.
- Preserve commits that predate the session. Use `--force-with-lease` only for
  a deliberate rewrite of session commits.
- Keep secrets out of output, logs, state, the tracker, commits, and reports.
- Use the tracker commands, label strings, closing keyword, and cross-repo
  reference form recorded in the Config block.
- Hold the claim label on a tracker issue until its pull request merges. A
  session abandoned before publication releases it and leaves one attributed
  explanation.
- Delegates read the materialised issue, spec, standards, and diff files under
  `.workspaces/<slug>/inputs/`. Only the planner receives pasted bodies.
- Finish at pull requests ready for human review. Watching checks, merging,
  and babysitting belong to a human.

## Autonomy

Proceed without asking on reversible, in-scope work. Claim the confirmed issue
set, create worktrees and branches, run checks, merge gated scopes, push
integration branches, open ready pull requests, and write the comments this
workflow requires.

Pause only for:

- confirmation of an issue set selected from the queue
- an existing pull request or claim label on a planned issue
- a product or preference decision that code, docs, or a safe probe cannot
  settle
- an irreversible action or authority outside the request

One fixer rule covers the whole session. A failing gate gets one fixer pass.
A second failing gate on the same scope or repo marks it `blocked` with its
evidence, and the session continues with the rest. Retry a transient runtime
failure. Record a persistent failure as a blocker with its evidence. "Do not
stop" extends persistence toward the same done predicate. Deployments, pull
request merges, deletions, and babysitting still require separate authority.

## Subagents

Every role runs as a fresh subagent of the current harness. A user prompt that
names a provider or model for a role ("implement with codex", "review with
opus") sends that role through the provider's CLI skill (`codex-cli`,
`claude-code-cli`, `opencode-cli`, or `cursor-sdk`) with the substituted role
prompt as its brief. A named implementer provider then owns every product edit in the
session, including fixes and conflict resolution.

Pick each role's model per `~/.agents/skills/MODELS.md`: planning and review use
judgment, implementation and fixes use precision, and pull-request writing uses
prose.

Read the role prompt immediately before use and replace every placeholder.
Each prompt points at `prompts/RULES.md`, which carries the write boundary,
commit shape, context rules, and scratch-artifact lifecycle for each task. Run
independent scopes in parallel, up to 4 at once unless the user sets another
cap.

| Route                    | Prompt                                   | Writes                           | Accepted result                                 |
| ------------------------ | ---------------------------------------- | -------------------------------- | ----------------------------------------------- |
| Plan the session         | [plan.md](prompts/plan.md)               | nothing                          | scope table and final slug                      |
| Implement one scope      | [implement.md](prompts/implement.md)     | its scope worktree               | `CANDIDATE <sha>` or `NO_CANDIDATE`             |
| Review one finished repo | [review.md](prompts/review.md)           | nothing                          | `APPROVED <sha>` or `REQUEST_CHANGES <sha>`     |
| Fix confirmed findings   | [fix.md](prompts/fix.md)                 | the named worktree               | `CANDIDATE <sha>` or `NO_CANDIDATE`             |
| Publish one repo         | [pr.md](prompts/pr.md)                   | integration branch and its PR    | `PR <url>`, `STALE <sha>`, or `NO_PR <reason>` |

A returned summary is a claim. Verify the SHA, clean tree, checks, and
published artifact before advancing. Create a scratch directory for every
dispatch and render it into `{{SCRATCH}}`. Accept a return only when that exact
directory no longer exists and `git status --porcelain` shows nothing beyond
the candidate commits. Record every dispatch and return in `STATE.md` before
the next transition consumes it.

## Playbooks

At each phase, read its playbook in full before acting. Load only the current
playbook. Follow its steps and completion criteria as written.

| Steps                       | Playbook                                       | Complete when                                               |
| --------------------------- | ---------------------------------------------- | ----------------------------------------------------------- |
| 0: resolve config           | [config.md](config.md)                         | The Config block is in `STATE.md`                           |
| 1-2: plan, provision        | [start-session.md](playbooks/start-session.md) | Scopes are planned, claims are live, worktrees are ready    |
| 3-5: implement, gate, merge | [build.md](playbooks/build.md)                 | Every scope is merged or blocked                            |
| 6: review each repo         | [review.md](playbooks/review.md)               | Every repo is reviewed or blocked                           |
| 7-8: publish, finish        | [open-prs.md](playbooks/open-prs.md)           | Every affected repo has a ready PR or a recorded reason     |

On resume, read `STATE.md`, then use the router in `start-session.md` to open
the playbook for the first incomplete step. Completed mutations stay complete.
