### Delegation

**You own agent placement. Choose the role, model, write boundary, and accepted
result; verify what comes back.**

The primary agent owns claims, state, provisioning, gates, triage, integration,
publication coordination, and the final report. Delegated agents own one
bounded result and never inherit the orchestrator's authority.

#### Preset

For a new session, explain these presets and ask the user which one to use before
planning, claiming issues, provisioning, or dispatching:

| Preset        | Use when                                                   | Contract                     |
| ------------- | ---------------------------------------------------------- | ---------------------------- |
| Same harness  | Every role runs in the active agent runtime | `presets/same-harness.md` |
| Cursor/Codex  | Cursor edits and Codex reviews              | `presets/cursor-codex.md` |
| Codex/Claude  | Codex edits and Claude reviews              | `presets/codex-claude.md` |

Use this question:

> Which delegation preset should this session use?
>
> 1. **Same harness:** every role uses the agent runtime running the session. Best
>    when you want the simplest setup.
> 2. **Cursor/Codex:** Cursor implements and fixes; Codex reviews. Planner and
>    PR author stay with the orchestrator. External runs keep delegation records and use
>    the preset's elevated local permissions.
> 3. **Codex/Claude:** Codex implements and fixes; Claude Opus 5 reviews.
>    Planner and PR author stay with the orchestrator. External runs keep delegation
>    records and use the preset's elevated local permissions.

Recommend Same harness when the user has no provider preference, but wait for
their answer. Never select a preset silently. On resume, reuse the preset in
`STATE.md`; ask only when state has no preset or the user requests a change.
Read only the selected preset file in full.

The preset owns role placement, provider commands, model policy, sandbox mode,
and provider run records. Record its name and resolved role map in `STATE.md`
as soon as the planner returns the final slug. Changing preset mid-session
requires an explicit user choice and a state entry explaining the change.

#### Roles

| Route                          | Prompt                    | Write boundary                              | Accepted result                             |
| ------------------------------ | ------------------------- | ------------------------------------------- | ------------------------------------------- |
| Plan the session               | `../prompts/plan.md`      | Read-only clones and supplied issues        | Complete plan and final slug                |
| Implement one issue-repo scope | `../prompts/implement.md` | One issue worktree                          | `CANDIDATE` or `NO_CANDIDATE`               |
| Fix confirmed findings         | `../prompts/fix.md`       | Named issue or integration worktree         | `CANDIDATE` or `NO_CANDIDATE`               |
| Review one exact candidate     | `../prompts/review.md`    | Read-only candidate and related candidates  | `APPROVED` or `REQUEST_CHANGES` for its SHA |
| Publish one repo pull request  | `../prompts/pr.md`        | Cleared integration head and its GitHub PR  | `PR`, `STALE`, or `NO_PR`                   |

The review route runs only when the Config block records `mode: reviewed`. In
`mode: fast` the orchestrator's gate is the only route a candidate crosses, and
the preset's reviewer placement stays unused.

#### Dispatch contract

Apply this contract to every role:

1. Read the role prompt immediately before use. Replace every declared
   placeholder. Use `none` only where the prompt permits it.
2. Record the role, scope, worktree, provider, model, applicable SHAs, and
   expected result in `STATE.md` before the run. Planning records those fields
   on return, before issue claims.
3. Run the role through the selected preset. An orchestrator-owned role runs
   directly. A delegated role gets one fresh agent and the fully substituted
   prompt. Delegated agents do not spawn more agents.
4. Run independent scopes in parallel only when their worktrees and outputs
   are disjoint. Serialize dependencies and shared writes. The session cap is
   4 unless the user sets another value; the runtime's lower cap wins.
5. Treat completions as queue events. Match each return to its recorded role
   and scope. Process useful evidence while other agents run instead of
   polling.
6. Accept only the result shape in the role table. Verify every claimed SHA,
   commit, clean tree, check, and GitHub artifact against the real source. When
   the preset requires a delegation record, also require a completed manifest,
   native usage, and parent verification.
7. Record the return, disposition, next state, and any delegation-record path
   before another transition consumes it. Use a fresh agent with consolidated
   context for a new role or candidate. Continue an existing agent only for the
   same unfinished task.
8. Remove a delegate's worktree once nothing further needs it. Its work is
   already durable in the recorded SHA, so the checkout is scratch space past
   that point.

#### Cleanup

A worktree stops being required when its scope is `merged` and the batch it
belongs to has cleared step 6. Remove it and its local branch:

```bash
git -C <repo> worktree remove <root>/.workspaces/<slug>/<repo>--issue-<n>
git -C <repo> branch -d sess/<slug>-issue-<n>
```

Keep a worktree while any later round, retry, or recorded blocker still points
at it. A `blocked` scope keeps its worktree as evidence until the session ends.
A `split` scope cleans up like any other once its reduced candidate merges.
Integration worktrees survive to step 9 by design, for the human who inherits
the pull request.

Delegation run records outlive their worktree. They are the artifact behind a
disposition, so leave every run directory, manifest, and stream file in place
and keep its path in `STATE.md`.

`git worktree remove` refuses a dirty tree. That refusal means the delegate
returned work nobody recorded, so record it and gate it before retrying the
removal. Reach for `--force` only after the tree holds nothing worth keeping.

#### Commits

Every session commit uses `<commit_prefix> <type>(<scope>): <summary>` from the
Config block and keeps the full subject within 72 characters. This overrides
only the `commit-push` commit operation's subject shape. Pull request titles
omit the prefix and follow the repository's live title convention.

**Complete when:** the selected preset and role map are in state, every run has
a recorded provider, model, write boundary, accepted return, and
artifact-backed disposition, and no worktree outlives the work that needed it.
