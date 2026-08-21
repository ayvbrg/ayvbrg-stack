---
name: work-until-done
description: Turn queued issues into one reviewed pull request per affected repo, or resume a session already in progress.
disable-model-invocation: true
---

# Work until done

Take issues off the tracker queue and work each one to **done**.

Done is a verified, non-draft pull request per affected repo, its issues linked
back to it. Publication ends the session. The pull request goes to a human,
who owns the merge.

Read [config.md](config.md) before step 1. It resolves the tracker, labels,
standards, and verification commands into a Config block in `STATE.md`,
and every later step reads that block instead of guessing.

## Modes

| Mode       | Review                                                                      | Select with     |
| ---------- | --------------------------------------------------------------------------- | --------------- |
| `reviewed` | Two independent reviewers, then a fixer, until a round confirms no Critical | default         |
| `fast`     | The gate alone                                                              | `fast` argument |

Both modes gate every candidate, integrate, and publish. They differ only in
what stands between a gated candidate and its pull request. Record the mode in
`STATE.md` at step 0 and keep it for the whole session, so a resume cannot
silently change what a candidate passed through.

A candidate is **cleared** once it passes its lane: `approved` in `reviewed`,
`gate-clean` in `fast`. Steps 6 through 9 act on cleared candidates, and the
status they carry names which bar they met.

## Non-negotiables

- One session uses one kebab-case slug and `.workspaces/<slug>/STATE.md`.
- Each affected repo gets `sess/<slug>`. Each issue-repo scope gets
  `sess/<slug>-issue-<n>`. Issue branches stay local.
- Every edit lands in a session worktree under `.workspaces/<slug>/`. The
  checkout those worktrees anchor to stays untouched. Provisioned env links are
  read-only.
- One writer owns each worktree. Independent worktrees may run in parallel;
  dependencies and shared writes serialize.
- The primary agent owns claims, state, provisioning, gates, triage,
  integration, publication coordination, and the final report.
- Preserve commits that predate the session. Use `--force-with-lease` only for
  a deliberate rewrite of session commits.
- Keep secrets out of output, logs, state, the tracker, commits, and reports.
- Use the tracker commands, label strings, closing keyword, and cross-repo
  reference form recorded in the Config block.
- Hold the claim label until the pull request merges and closes the issue. A
  session abandoned before publication releases it and leaves one attributed
  explanation.
- Give delegated agents the materialised issue, spec, standards, and diff files
  under `.workspaces/<slug>/inputs/`. Only the planner receives pasted issue
  bodies. No delegate fetches an issue or crawls docs itself.
- Finish at pull requests ready for human review. This skill publishes.
  Watching checks, merging a pull request, and babysitting belong to a human.

## Autonomy

Proceed without asking on reversible, in-scope work: claim the confirmed issue
set, create local worktrees and branches, run checks, integrate approved
candidates, push integration branches, open ready pull requests, and write the
issue and pull request comments this workflow requires.

Pause only for:

- delegation preset selection at the start of a new session
- confirmation of an issue set selected from the queue
- an existing pull request or claim label on a planned issue
- a product or preference decision that code, docs, or a safe probe cannot
  settle
- approval to publish a reduced scope without its residue
- an irreversible action or authority outside the request

Retry transient runtime failures through the selected preset. Candidate defects
consume the existing fixer budget. Record a real blocker with its evidence
instead of spinning. "Do not stop" extends persistence toward the same done
predicate; it grants no authority to deploy, merge a pull request, delete, or babysit.

## Subagents

Read [delegation/CONTRACT.md](delegation/CONTRACT.md) before the first role
run. It selects one delegation preset, then owns role placement, concurrency,
prompt substitution, and result shapes. A new session starts only after the
user selects its preset.

The orchestrator stays in the lead. Delegated agents own one bounded artifact,
do not spawn children, and do not write outside their named worktree or tracker
boundary. A returned summary is a claim. The orchestrator verifies the real
SHA, diff, check, and published artifact before advancing.

## Writing the reply

Before any tracker or pull request write, read the sources named in the Config
block's `github_voice` row, then load `unslop` and
`writing-clearly-and-concisely`. Those sources own voice, callouts,
attribution, titles, and pull request structure.

The final reply uses the completion report in `playbooks/open-prs.md`. State
the result first. Include only evidence from the current session.

## Comments

Comments explain a non-obvious reason. Let code, assertions, and logs describe
what happened. Apply the same rule to delegated diffs and verification scripts.

## Playbooks

At each phase, read its playbook in full before acting. Keep later playbooks
out of context until their phase. Do not replace a playbook with a shorter
bespoke plan.

| Steps                        | Playbook                                               | Mode       | Complete when                                            |
| ---------------------------- | ------------------------------------------------------ | ---------- | -------------------------------------------------------- |
| Delegation contract          | [CONTRACT.md](delegation/CONTRACT.md)                  | both       | Preset, roles, models, and accepted results are recorded |
| 0: resolve config            | [config.md](config.md)                                 | both       | The Config block is in `STATE.md`                        |
| 1-2: select, plan, provision | [start-session.md](playbooks/start-session.md)         | both       | Issues are claimed and integration worktrees are ready   |
| 3-4: implement and gate      | [build-candidates.md](playbooks/build-candidates.md)   | both       | Every scope has a gated candidate SHA or blocker         |
| 5: review and fix            | [review-candidates.md](playbooks/review-candidates.md) | `reviewed` | Every scope is approved, split with approval, or blocked |
| 5: carry the gate            | [fast-lane.md](playbooks/fast-lane.md)                 | `fast`     | Every scope is gate-clean or blocked                     |
| 6-7: integrate and clear     | [integrate.md](playbooks/integrate.md)                 | both       | Every repo has a cleared integration SHA                 |
| 8-9: publish and finish      | [open-prs.md](playbooks/open-prs.md)                   | both       | Every affected repo has a verified ready PR              |

On resume, read `STATE.md`, then use the router in `start-session.md` to open
the playbook for the first incomplete step. Completed mutations stay complete.
