# Agent skills

This directory holds the shared agent rules, skills, roles, and playbooks.

## Use ayvbrg mode

Start a request with `Call the Skill tool with ayvbrg-mode.` The mode chooses
one primary playbook from the work being requested. It then loads companion
skills and principle skills when their conditions apply.

The examples below describe intent. Exact trigger phrases are unnecessary.

## Choose the primary playbook

| Playbook | Example request |
| --- | --- |
| [Investigation](skills/ayvbrg-mode/playbooks/investigation.md) | "Why does the sync worker save its cursor before dispatching callbacks? Check the implementation and history. Recommend whether we should keep it. Do not change code." |
| [Bug fix](skills/ayvbrg-mode/playbooks/bug-fix.md) | "Notifications appear twice after the desktop app reconnects. Reproduce it, find the root cause, fix it, and prove the original flow now works." |
| [Perf issue](skills/ayvbrg-mode/playbooks/perf-issue.md) | "Opening the command palette takes 1.8 seconds with 10,000 commands. Capture a baseline trace and get it below 500 ms without changing behavior." |
| [Hillclimb](skills/ayvbrg-mode/playbooks/hillclimb.md) | "Systematically reduce cold-start time by at least 50%. Run at least ten measured attempts. Keep or revert one change per attempt." |
| [Runtime forensics](skills/ayvbrg-mode/playbooks/runtime-forensics.md) | "The app uses 35% CPU while idle. Attach to the running process and diagnose the cause. I only want the diagnosis for now." |
| [Trace forensics](skills/ayvbrg-mode/playbooks/trace-forensics.md) | "Here is `/tmp/renderer.cpuprofile`. Find the hot path, map it to source, and explain why the window freezes." |
| [Feature](skills/ayvbrg-mode/playbooks/feature.md) | "Add resumable uploads. A cancelled upload should resume from its last confirmed chunk after restart." |
| [Refactoring](skills/ayvbrg-mode/playbooks/refactoring.md) | "Replace the repeated provider switch statements with one registry. Preserve behavior and prove the old and new outputs match." |
| [Prototype](skills/ayvbrg-mode/playbooks/prototype.md) | "I cannot decide whether editing a table row should happen inline or in a side panel. Build both as throwaway variants and recommend one." |
| [Visual parity](skills/ayvbrg-mode/playbooks/visual-parity.md) | "Port the settings panel from Tailwind to CSS modules. It must match the current implementation with a zero-pixel diff." |
| [Authoring a skill](skills/ayvbrg-mode/playbooks/authoring-a-skill.md) | "Update the deployment skill so it distinguishes preview deployments from production releases. Keep the instructions short." |
| [Eval](skills/ayvbrg-mode/playbooks/eval.md) | "Before replacing the explorer prompt, test whether the shorter version still finds the correct entry points and test commands." |
| [Babysit](skills/ayvbrg-mode/playbooks/babysit.md) | "Get PR #412 merge-ready. Handle review threads and CI, but do not merge it." |
| [Babysit](skills/ayvbrg-mode/playbooks/babysit.md), check mode | "Check whether PR #412 is green and tell me what remains." |
| [Babysit](skills/ayvbrg-mode/playbooks/babysit.md), threads-only mode | "Address the Bugbot comments on PR #412. Do not work on unrelated CI failures." |
| [Shipping](skills/ayvbrg-mode/playbooks/shipping.md) | "The stack from #412 through #416 is green. Verify each PR independently and land the safe part of the stack." |
| [Work until done](skills/ayvbrg-mode/playbooks/work-until-done.md) | "The approved spec and ticket graph are in `docs/payments/`. Implement every ticket across the API and web repositories. Do not stop until each repository has a reviewed PR." |
| [Autonomous run](skills/ayvbrg-mode/playbooks/autonomous-run.md) | "There are no tickets. Keep working until the CLI passes every conformance fixture and the end-to-end smoke test is green." |
| [Orchestrate](skills/ayvbrg-mode/playbooks/orchestrate.md) | "Own this migration for the next week. It covers 60 services and many stacked PRs. Coordinate the agents and give me a status report twice a day." |
| [Autopilot-full](skills/ayvbrg-mode/playbooks/autopilot-full.md) | "Here are twenty independent changes. Run them in full autopilot. Build, verify, and merge each one when its independent verdict passes." |
| [Autopilot-stack](skills/ayvbrg-mode/playbooks/autopilot-stack.md) | "Build these twelve dependent changes as one linear Graphite stack. Verify every PR, but leave the whole stack for me to review and land." |
| [Session pickup](skills/ayvbrg-mode/playbooks/session-pickup.md) | "Continue from `/tmp/payments-migration-handoff.md`. Do not redo completed investigation or implementation." |
| [Pause safely](skills/ayvbrg-mode/playbooks/pause-safely.md) | "Pause safely. I need to restart the editor and want another agent to resume without guessing." |
| [Multi-phase plan](skills/ayvbrg-mode/playbooks/multi-phase-plan.md) | "Write an execution plan for migrating authentication across eight stacked PRs. Start with a spec and tickets. Do not implement anything." |
| [Worktree cleanup](skills/ayvbrg-mode/playbooks/worktree-cleanup.md) | "My disk is almost full. Audit the worktrees and simulators, delete only confirmed stale ones, and preserve anything used by an active chat." |
| [Opening a PR](skills/ayvbrg-mode/playbooks/opening-a-pr.md) | "The implementation is finished. Clean the diff, shape the commits, and open a reviewable PR. Do not merge it." |

## Resolve common overlaps

| Request | Route |
| --- | --- |
| Diagnose and fix one performance regression. | Perf issue |
| Keep testing measured changes until one metric reaches a target. | Hillclimb |
| Attach to a running process and diagnose it. | Runtime forensics |
| Analyze a profile that has already been captured. | Trace forensics |
| Change product behavior. | Feature |
| Change structure without changing behavior. | Refactoring |
| Build variants to decide what should be built. | Prototype |
| Make two interfaces look exactly the same. | Visual parity |
| Get a PR green and merge-ready. | Babysit |
| Verify and land a green PR or stack. | Shipping |
| Finish one large task without stopping. | Autonomous run |
| Implement an approved spec and ticket graph. | Work until done |
| Coordinate a project that will outlive one agent session. | Orchestrate |
| Build, verify, and merge independent PRs autonomously. | Autopilot-full |
| Build a reviewed stack that the operator will land. | Autopilot-stack |

## Companion skill examples

Companion skills add a focused method to the selected playbook. They do not
replace its ownership or completion criteria.

| Skill | When it joins the route |
| --- | --- |
| `how` | A nontrivial change first needs a map of the existing runtime flow and ownership. Example: "Add cache invalidation to the sync service." |
| `why` | A request asks for motivation or regression history. Example: "This retry limit changed from five to two last month. Find out why." |
| `architect` | Code will cross a function or module boundary. Example: "Add retries across the HTTP adapter, service, and persistence boundary." |
| `swarm` | The work needs parallel coverage, races, or partitions. Example: "Check all 34 packages for callers of the deprecated configuration key." |
| `arena` | Several credible designs or implementations should compete. Example: "Produce competing parser implementations, choose a base, and graft the strongest parts." |
| `interrogate` | A contested design needs adversarial review before shipping. Example: "Challenge every assumption in this authorization design." |
| `figure-it-out` | A large or unusual workflow does not fit a bundled playbook. Example: "Migrate this home-grown RPC layer across the whole monorepo." |
| `show-me-your-work` | Work is long, autonomous, or reviewed after the operator steps away. Example: "I am going to bed. Keep working and leave an auditable record of every decision." |
| `reflect` | A completed or troubled session produced lessons worth keeping. Example: "Run a retrospective and propose durable skill or tooling improvements." |
| `unslop` | Any reply, document, error message, or other prose. It is automatic in ayvbrg mode. |
| `writing-for-agents` | A skill, `AGENTS.md`, `CLAUDE.md`, or agent-facing reference changes. |
| `technical-writing` | A document, RFC, readme, PR description, or commit message changes. |
| `deslop` | Code is about to be committed. |
| `no-comments` | Code is about to be reviewed. |
| `playwright-cli` | A browser, Electron, or web interface must be driven and verified. |
| Repository verification skill | A CLI, TUI, native app, or service has its own control skill. |
| `create-verification-skill` | The repository has no reliable way to drive and verify its user-facing behavior. |
| `tdd` | A bug has a cheap local failing test that can land before its fix. |
| `to-spec` | A multi-phase plan needs an approved specification. |
| `to-tickets` | The approved specification needs a dependency-ordered ticket graph. |

## Bugbot and issue triage

These routes are separate.

- "Address the Bugbot comments on PR #412" selects Babysit in threads-only
  mode and uses the Bugbot review rubric.
- "Triage issue #412 and decide whether it is ready for an agent" calls the
  separate `triage` skill.

## Principle skill examples

Principles are conditional leaf skills. The selected playbook loads a
principle when the request or implementation reaches its condition.

| Principle | Example condition |
| --- | --- |
| `Laziness Protocol` | "Refactor this service. Add an abstraction only if it removes more complexity than it creates." |
| `Foundational Thinking` | "Design the data model and concurrency ownership before implementing the scheduler." |
| `Redesign from First Principles` | "Add offline operation as if it had been required from the first version." |
| `Subtract Before You Add` | "Replace this legacy pipeline. Delete dead stages before introducing the new path." |
| `Minimize Reader Load` | "This module takes five files to understand. Simplify the path from request to result." |
| `Outcome-Oriented Execution` | "Complete the migration without leaving permanent compatibility layers between the old and new systems." |
| `Experience First` | "Choose between the simpler implementation and the interaction users will understand immediately." |
| `Exhaust the Design Space` | "There is no precedent for this interaction. Try several credible designs before choosing." |
| `Build the Lever` | "Rename this protocol across 200 files and give reviewers a repeatable way to verify it." |
| `Model the Domain` | "These twelve booleans describe upload state. Replace them with a structure that represents valid transitions." |
| `Boundary Discipline` | "Validate webhook input once at the HTTP boundary and keep the domain logic typed and pure." |
| `Type System Discipline` | "Redesign these IDs and result types so invalid combinations cannot compile." |
| `Make Operations Idempotent` | "This deployment command may restart after any step. Re-running it must converge safely." |
| `Migrate Callers Then Delete Legacy APIs` | "Introduce the new client API, migrate every caller, and remove the old API in the same change." |
| `Separate Before Serializing Shared State` | "Eight agents need to update this migration. Give each one separate files or branches before considering a lock." |
| `Prove It Works` | "Drive the real upload flow against the built application instead of stopping at unit tests." |
| `Fix Root Causes` | "The reconnect bug causes three symptoms. Find the mechanism instead of patching each symptom." |
| `Sequence Work into Verifiable Units` | "Split this migration into commits where each commit passes its own check and can be reviewed independently." |
| `Guard the Context Window` | "Analyze these large traces and 40 package reports without copying raw output into the coordinator conversation." |
| `Never Block on the Human` | "Choose a reversible implementation detail yourself, test it, and show me the result." |
| `Encode Lessons in Structure` | "Agents keep forgetting this restriction. Add a validation check instead of another paragraph of instructions." |

A request can activate several companion skills and principles while keeping
one primary playbook. A cross-module feature, for example, selects Feature and
then loads `how`, `architect`, `arena`, `Model the Domain`, and `Prove It Works`
as their conditions arise.
