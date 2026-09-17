# Agent configuration

This directory contains the repository-owned instructions, skills, playbooks, and custom agent definitions. [Ayvbrg mode](skills/ayvbrg-mode/SKILL.md) selects an engineering workflow and loads the skills that workflow needs. Each skill can also be invoked directly. Installed plugins and system skills are separate from this catalog.

Examples below use Codex's `$skill-name` notation. Ticket references, PR numbers, and source paths are examples to replace with the task's actual targets.

```text
$ayvbrg-mode Add resumable uploads. A cancelled upload must resume from its last confirmed chunk after restart.
$interrogate Review the current work, including local edits. Report findings without changing files.
$how Trace how upload cancellation reaches the storage client.
$why Explain why the retry limit was introduced, using Git history and linked issues.
```

## Installation and updates

The standalone [link script](../../link-agent-skills.sh) installs this catalog from the checkout that contains the script. It does not install Nix, packages, or the rest of the Mac configuration.

From the dotfiles checkout intended to supply the active configuration:

```bash
./link-agent-skills.sh
./link-agent-skills.sh check
```

The first command updates managed copies and links. `check` inspects them without changing them and exits with an error for missing, stale, or mismatched targets. Running the script from another worktree points the managed links at that worktree.

The full Mac setup uses [bootstrap.sh](../../bootstrap.sh) and [Home Manager](../../home/dotfiles.nix). Home Manager sources agent configuration from `$HOME/dotfiles/config/agents`. A successful full activation already installs the catalog. `./bootstrap.sh check` performs broader repository and managed-link checks; it is not an agent-only check.

| Source | Installed form | Update behavior |
| --- | --- | --- |
| [Global instruction map](AGENTS.md) | Copied to `~/.local/state/dotfiles/AGENTS.md`; client instruction paths link to that copy. | Refresh through the link script or full activation after edits. |
| [Rules](rules) and [skills](skills) | Directory symlinks at `~/.agents/rules` and `~/.agents/skills`. | Edits in the linked checkout are visible through the links. |
| [Claude Code roles](agents/claude) | Individual links under `~/.claude/agents`; the skill catalog also links at `~/.claude/skills`. | Existing linked files update with the source checkout. |
| [Codex roles](agents/codex) | Regular file copies under `~/.codex/agents`. | Refresh after role edits. Codex role files are copied rather than symlinked. |
| [Cursor roles](agents/cursor) and selected rules | Individual links under `~/.cursor/agents` and `~/.cursor/rules`. | Existing linked files update with the source checkout. |

The script refuses to replace a regular file at a symlink destination. Its managed copy destinations are refreshed as regular files. It also removes the retired `ayvbrg-agent` definitions and recognized retired Cursor rule links. The exact target list lives in the script.

The `opencode-go/...` model IDs in [Delegate](skills/delegate/SKILL.md#codex-subagents) are provider routes through Codex Router. They do not require an OpenCode installation.

Re-run installation after adding a managed target or changing a copied file. Updating the source checkout alone does not refresh the copied instruction map or Codex roles.

This repository does not define a separate T3 Code installation target. T3's selected agent backend determines which installed instructions and skills it can use. The [transcript rule](rules/transcripts.md) separately documents T3's history store.

## Invocation and ownership

| Entry | Meaning |
| --- | --- |
| `$ayvbrg-mode <request>` in Codex | Configure the current agent to select and run a playbook. |
| `$<skill-name> <request>` in Codex | Invoke the named skill directly. |
| `/<skill-name> <request>` in Claude Code | Invoke the named installed skill. |
| A `SKILL.md` path with a request to follow it | Use the [skill-dispatch fallback](rules/skills.md) when native invocation is unavailable. |

A description states when a skill applies. Its invocation policy still controls automatic discovery. Skills with `disable-model-invocation: true` require explicit invocation or dispatch from an active workflow. Their `agents/openai.yaml` files also set `allow_implicit_invocation: false`. The UI summary and default prompt describe the same entry point; they do not change that policy.

Ayvbrg mode stays with the current agent. It reads its principle index for a multi-step task, selects the primary playbook, and copies the resolved steps into the todo list. A skipped step remains with `skip: <reason>`. Companion skills supply specific methods without taking ownership of the whole task.

A bundled playbook can have a repository extension at:

```text
<workspace-root>/docs/agents/playbook-<playbook>.md
```

For example, `docs/agents/playbook-feature.md` extends [Feature](skills/ayvbrg-mode/playbooks/feature.md). The agent reads both files in full. The repository extension wins where their instructions conflict. [The playbook resolver](skills/ayvbrg-mode/SKILL.md#playbooks) owns this convention.

## Task boundaries

[Opening a PR](skills/ayvbrg-mode/playbooks/opening-a-pr.md) owns repository delivery. The current defaults are:

- Completed repository changes are verified, committed, pushed, and published as a ready GitHub PR, or update the task's existing PR. Explicit limits such as local-only, commit-only, push-only, or draft take precedence.
- PRs remain open for the user to review and merge. An explicit request to merge the named targets uses Shipping. Opening a PR does not start monitoring or authorize a merge.
- Read-only requests return findings. Planning ends with the requested plan or tracker records. Neither route implies implementation or PR publication.
- Use relevant available connectors for the task. Slack and Notion do not require the user to name the service first.
- Production-data procedures live in [Access production data](skills/access-production-data/SKILL.md).

[Transcripts](rules/transcripts.md) normally permits history searches only for explicit recall or history requests, in the current app and project. A worktree-cleanup request also permits relevant checks across Claude Code, Codex, and T3 Code for the selected repositories and their worktrees. Sessions are scoped by project metadata before message contents are read.

The remaining rule owners are [Python](rules/python.md) for `uv` execution, [Communication](rules/communication.md) for writing to people outside the session, [GitHub](rules/github.md) for alerts and attribution, and [Skill dispatch](rules/skills.md) for skill resolution. [AGENTS.md](AGENTS.md) is the conditional map to those rules, not a second workflow manual.

## Playbooks and examples

Configuration-wide audits and cleanup use [Agent config audit](skills/ayvbrg-mode/playbooks/agent-config-audit.md), including its inventory, decision record, and independent panel. For other work, the mode routes an approved tracker spec and ticket graph to Plan-dispatch. A large or cross-cutting task without that graph uses [Figure it out](skills/figure-it-out/SKILL.md), even when a narrower playbook fits part of it. Focused work uses the matching playbook below.

| Playbook | Scope and completion | Example prompt |
| --- | --- | --- |
| [Investigation](skills/ayvbrg-mode/playbooks/investigation.md) | Explain or diagnose, then return cited findings without edits. | `$ayvbrg-mode Explain why the sync worker saves its cursor before callbacks. Inspect code and Git history. Do not change files.` |
| [Bug fix](skills/ayvbrg-mode/playbooks/bug-fix.md) | Reproduce the defect, fix its root cause, and verify the actual behavior. | `$ayvbrg-mode The scroll position drifts while idle. Reproduce it, fix it, and verify the fix in the app.` |
| [Perf issue](skills/ayvbrg-mode/playbooks/perf-issue.md) | Fix a measured performance problem against a baseline. | `$ayvbrg-mode The virtualized list takes two seconds to open. Measure the bottleneck, fix it, and compare before and after.` |
| [Hillclimb](skills/ayvbrg-mode/playbooks/hillclimb.md) | Improve one metric through measured experiments and accepted increments. | `$ayvbrg-mode Reduce this benchmark's p95 below 100 ms. Keep correctness checks passing and record each experiment.` |
| [Runtime forensics](skills/ayvbrg-mode/playbooks/runtime-forensics.md) | Diagnose a live symptom through instrumentation. | `$ayvbrg-mode Diagnose why this local process uses CPU while idle. Capture runtime evidence and return a diagnosis only.` |
| [Trace forensics](skills/ayvbrg-mode/playbooks/trace-forensics.md) | Analyze an existing trace, profile, or heap artifact. | `$ayvbrg-mode Analyze profiles/idle.cpuprofile and identify the hot path. Do not implement a fix.` |
| [Feature](skills/ayvbrg-mode/playbooks/feature.md) | Establish or reuse the design, delegate implementation, and verify the result. A prior spec is optional. | `$ayvbrg-mode Add resumable uploads with recovery after app restart.` |
| [Refactoring](skills/ayvbrg-mode/playbooks/refactoring.md) | Change structure while preserving behavior. | `$ayvbrg-mode Replace the repeated provider switches with one registry. Preserve behavior and verify equivalent outputs.` |
| [Prototype](skills/ayvbrg-mode/playbooks/prototype.md) | Settle a design question with an observable experiment. | `$ayvbrg-mode Prototype two keyboard-navigation layouts so we can compare them before choosing one.` |
| [Agent config audit](skills/ayvbrg-mode/playbooks/agent-config-audit.md) | Audit the current configuration, discuss policy changes, verify approved cleanup, and reconcile independent reviews. | `$ayvbrg-mode Audit my agent configuration. Preserve my workflows and discuss behavioral changes before applying them. Leave publication and activation pending.` |
| [Eval](skills/ayvbrg-mode/playbooks/eval.md) | Compare instruction variants with a fixed candidate model and reasoning level. Return evidence and a recommendation. | `$ayvbrg-mode Evaluate these two skill prompts on the same tasks. Keep the model and reasoning fixed; do not adopt either yet.` |
| [Babysit](skills/ayvbrg-mode/playbooks/babysit.md) | Check, watch, handle comments, or fix blockers according to the requested mode. Stop before merging. | `$ayvbrg-mode Get PR 123 merge-ready. Fix valid blockers and leave it open for me.` |
| [Shipping](skills/ayvbrg-mode/playbooks/shipping.md) | Verify each PR independently and merge the authorized, verified dependency set. | `$ayvbrg-mode Verify and merge PRs 412 through 416 in this repository, in dependency order. Stop each path at an unverified PR.` |
| [Plan-dispatch](skills/plan-dispatch/SKILL.md) | Launch a worker for an approved plan, or run its ticket graph through implementation and two independent reviews. | `$ayvbrg-mode Dispatch this approved plan in a new worker task. Complete its tickets and publish reviewed PRs. Leave merging to me.` |
| [Autonomous run](skills/ayvbrg-mode/playbooks/autonomous-run.md) | Pursue an explicitly requested goal with Codex's native goal lifecycle and the applicable execution workflow. | `$ayvbrg-mode Start a goal to fix the failing import tests and publish the verified changes. Leave the PR open.` |
| [Session pickup](skills/ayvbrg-mode/playbooks/session-pickup.md) | Check a supplied handoff against current state and resume the remaining work. | `$ayvbrg-mode Resume from <handoff-path>. Verify the branch and remaining work, then continue within that scope.` |
| [Pause safely](skills/ayvbrg-mode/playbooks/pause-safely.md) | Preserve work and save a handoff for an actual pause. | `$ayvbrg-mode Pause safely. I need to restart the editor. Save the handoff and tell me where to resume.` |
| [Multi-phase plan](skills/ayvbrg-mode/playbooks/multi-phase-plan.md) | Save an approved spec and dependency graph in the configured tracker, then stop. | `$ayvbrg-mode Plan the authentication migration in the configured tracker. Prepare the spec and tickets; do not implement them yet.` |
| [Worktree cleanup](skills/ayvbrg-mode/playbooks/worktree-cleanup.md) | Check usage, preserve useful local files, and remove confirmed disposable worktrees within the requested scope. | `$ayvbrg-mode Clean up this repository's unused worktrees. Commit useful project work, save useful artifacts, and preserve active worktrees.` |
| [Opening a PR](skills/ayvbrg-mode/playbooks/opening-a-pr.md) | Prepare and publish completed repository changes within the requested stopping point. | `$ayvbrg-mode Publish the completed changes as a ready PR against main. Include the verification results and leave it open.` |

### Planning and execution

The tracker spec owns scope and design decisions. Tickets own dependencies, acceptance criteria, and verification requirements. [Multi-phase plan](skills/ayvbrg-mode/playbooks/multi-phase-plan.md) uses [To spec](skills/to-spec/SKILL.md) and [To tickets](skills/to-tickets/SKILL.md) to prepare those records. No separate execution appendix is required.

The local tracker uses `docs/plans/`. [Init-ayvbrg-skills](skills/init-ayvbrg-skills/SKILL.md) sets it up from [issue-tracker-local.md](skills/init-ayvbrg-skills/issue-tracker-local.md). `plan-add` captures an idea and its surroundings in `drafts/<id>/plan.md`. The human chooses Wayfinder or grilling and settles the decisions; maps live inside the draft's `map/` folder. Investigations with no change stay in drafts. [Plan-write](skills/plan-write/SKILL.md) calls `to-spec` and moves the settled folder to `next/`. `to-tickets` creates approved vertical slices under its `tickets/`, each linked to the parent spec. [Plan-dispatch](skills/plan-dispatch/SKILL.md) executes approved tickets within recorded grants; `plan-sync` closes verified delivery. The whole folder moves together. `plan-status` reports without edits; `plan-retro` proposes lessons. [Plan-spec](skills/plan-spec/SKILL.md) owns layout and lifecycle; the source skills retain their formats. Global installation does not migrate project records or move them into dotfiles.

The current session is the coordinator. When asked to dispatch a plan in a new task, it launches a fresh worker session using the Plan dispatcher role. That worker runs the ticket graph, accepts and integrates leaf results, and publishes within the recorded operations. Implementers and fixers own code changes. Both independent reviews must complete before publication. The coordinator's launch step ends after its launch receipt; the worker continues independently.

Session-owned notes live in `docs/agents/internal/<session-id>/`. Coordinators exchange durable messages through `docs/agents/inbox/<coordinator-id>/`, not peer chats or private context reads. Handoffs live in `docs/agents/handoffs/`. Existing workspace `docs/` and root `media/<plan-id>/` hold shared findings and assets. [Session ownership](skills/plan-spec/references/sessions.md) defines readers, writers, inbox acknowledgment, and recovery. Files do not wake sessions or commit themselves; there is no global preferences file.

Autonomous run supplies goal persistence; Plan-dispatch supplies execution from tickets. A goal alone does not create a new app task. A focused Feature request can establish its design directly without a multi-phase plan.

### PR status and delivery

Babysit has four modes. A status failure does not expand a read-only request into permission to fix code.

| Request | Mode | Example |
| --- | --- | --- |
| Inspect current status once. | `check` | `$ayvbrg-mode Check PR 123 and report what is pending. Do not change anything.` |
| Monitor checks and report their result. | `watch` | `$ayvbrg-mode Watch CI on PR 123 and report when it finishes.` |
| Fix blockers until merge-ready. | `drive` | `$ayvbrg-mode Babysit PR 123 until it is merge-ready. Leave merging to me.` |
| Handle specified review comments. | `threads-only` | `$ayvbrg-mode Address the Bugbot comments on PR 123. Keep unrelated CI work out of scope.` |

[Opening a PR](skills/ayvbrg-mode/playbooks/opening-a-pr.md) owns PR preparation and stack publication. [Babysit](skills/ayvbrg-mode/playbooks/babysit.md) owns requested monitoring and blocker fixes. [Shipping](skills/ayvbrg-mode/playbooks/shipping.md) owns an explicitly requested merge after independent verification. The playbooks use GitHub and its stack tooling; a chain of base branches alone does not establish native stack membership.

For a narrower delivery operation:

```text
$commit-push Commit the intended changes only. Leave the branch local.
$commit-push Push the current task branch. Do not create or update a PR.
$commit-push Publish the verified task changes as a ready PR against main.
```

### Direct skill examples

| Need | Prompt |
| --- | --- |
| Explain one symbol. | `$how Trace cancelUpload from the UI action to the storage request.` |
| Recover rationale. | `$why Explain why this timeout exists. Search Git history and linked issues.` |
| Investigate every authorized source category. | `$why Run a full source panel on this retry policy. Include Slack and Notion for this project.` |
| Understand both mechanics and rationale. | `$zoom-out Help me understand this change: what it does, how it works, and why it exists.` |
| Design without implementation. | `$architect Design-only: propose the module boundary for resumable uploads. Return the design package without implementation.` |
| Compare competing designs. | `$arena Produce competing designs for this cache API, select a base, and combine compatible ideas.` |
| Cover independent areas. | `$swarm Audit each package's cancellation handling. Give workers separate scopes and return one report.` |
| Review current work. | `$interrogate Review the current changes, including relevant untracked files. Do not edit them.` |
| Request an adversarial review. | `$interrogate mode=adversarial Review the current changes.` |
| Review an explicit committed range. | `$interrogate Review main...HEAD only.` |
| Build test-first. | `$tdd Add retry cancellation through the approved public test boundary, one red-to-green slice at a time.` |
| Improve this setup from the session. | `$reflect Review this session and propose skill or tooling improvements. Let me select which changes to apply.` |
| Keep a decision trail. | `$show-me-your-work Record decisions and evidence for this migration so I can review them later.` |
| Recall earlier work. | `$recall Catch me up on this project's recent Codex conversations about payments.` |
| Research public material. | `$research Compare the retry guarantees in these public libraries and save reusable findings.` |
| Edit prose. | `$unslop Tighten this explanation while preserving its meaning.` |
| Start a learning workspace. | `$teach Help me learn distributed systems here over several sessions.` |
| Re-explain the current point. | `$wait-what Explain that last recommendation with context and simpler terms.` |

## Skill catalog

The catalog contains 72 skills: 57 workflow or reference skills and 15 principles. The per-skill frontmatter and `agents/openai.yaml` are authoritative for invocation policy.

From the repository root, these commands count all skills, principle skills, and explicit-only skills, respectively:

```bash
rg --files config/agents/skills -g SKILL.md | wc -l
rg --files config/agents/skills -g SKILL.md | rg '/principle-' | wc -l
rg -l '^disable-model-invocation: true$' config/agents/skills -g SKILL.md | wc -l
```

### Workflow and reference skills

| Skill | Entry point or result |
| --- | --- |
| [ayvbrg-mode](skills/ayvbrg-mode/SKILL.md) | Select and run the engineering playbook for the task. |
| [how](skills/how/SKILL.md) | Trace runtime behavior, ownership, and where changes belong. |
| [why](skills/why/SKILL.md) | Investigate design rationale with cited evidence and explicit uncertainty. |
| [zoom-out](skills/zoom-out/SKILL.md) | Explain what a change is, how it works, and why it exists. |
| [show-me](skills/show-me/SKILL.md) | Explain the current topic with diagrams, code sketches, or HTML visuals. |
| [visual-pr](skills/visual-pr/SKILL.md) | Create or update a PR with a concise visual outline. |
| [design-control-loop](skills/design-control-loop/SKILL.md) | Design an agentic control loop with the user, then build local commands and a scheduled workflow. |
| [recall](skills/recall/SKILL.md) | Rebuild recent working context across explicitly requested history. |
| [blast-radius](skills/blast-radius/SKILL.md) | Investigate downstream risks and verify safety claims about a change. |
| [architect](skills/architect/SKILL.md) | Explore module and interface designs, with a design-only entry when requested. |
| [codebase-design](skills/codebase-design/SKILL.md) | Supply vocabulary and methods for deep modules, seams, and testable interfaces. |
| [arena](skills/arena/SKILL.md) | Compare competing attempts, select a base, and integrate compatible ideas. |
| [swarm](skills/swarm/SKILL.md) | Coordinate coverage slices or races and return one aggregate report. |
| [interrogate](skills/interrogate/SKILL.md) | Review code, requirements, and repository standards together; select adversarial mode at workflow checkpoints. |
| [figure-it-out](skills/figure-it-out/SKILL.md) | Design and execute a workflow for large, cross-cutting, or unmatched work. |
| [show-me-your-work](skills/show-me-your-work/SKILL.md) | Keep a canonical decision trail linked to evidence. |
| [handoff](skills/handoff/SKILL.md) | Save the current context in a document a fresh agent can use. |
| [reflect](skills/reflect/SKILL.md) | Review the session for improvements, then apply the user's selected edits. |
| [teach](skills/teach/SKILL.md) | Establish or continue a learning mission across sessions. |
| [wait-what](skills/wait-what/SKILL.md) | Re-pitch an unclear response with context and simpler technical language. |
| [tdd](skills/tdd/SKILL.md) | Build through public-interface tests, one red-to-green slice at a time. |
| [diagnosing-bugs](skills/diagnosing-bugs/SKILL.md) | Diagnose difficult bugs or slowness and verify the resulting fix. |
| [prototype](skills/prototype/SKILL.md) | Test logic, state, or UI options with a throwaway experiment. |
| [create-verification-skill](skills/create-verification-skill/SKILL.md) | Create a reusable project procedure for verifying the real app. |
| [maintain-verification-skill](skills/maintain-verification-skill/SKILL.md) | Audit or repair an existing verification skill and its feature map. |
| [agent-browser](skills/agent-browser/SKILL.md) | Browser CLI fallback after checking T3 Code or Codex in-app browser tools. |
| [unslop](skills/unslop/SKILL.md) | Edit prose to remove AI writing patterns. This skill does not itself dispatch a prose delegate. |
| [technical-writing](skills/technical-writing/SKILL.md) | Write documentation and technical messages for readers outside the conversation. |
| [writing-for-agents](skills/writing-for-agents/SKILL.md) | Write agent instructions, trigger descriptions, and context pointers. |
| [deslop](skills/deslop/SKILL.md) | Remove machine-written code patterns from the intended diff. |
| [no-comments](skills/no-comments/SKILL.md) | Clean comments in task changes before review, investigate pending evidence, and act on accepted findings. Skip review-only requests. |
| [make-pr-easy-to-review](skills/make-pr-easy-to-review/SKILL.md) | Prepare a branch, diff, or PR for review while preserving behavior. |
| [commit-push](skills/commit-push/SKILL.md) | Commit, push, or publish according to the requested operation. |
| [resolving-merge-conflicts](skills/resolving-merge-conflicts/SKILL.md) | Resolve an in-progress Git merge or rebase through completion. |
| [to-spec](skills/to-spec/SKILL.md) | Turn an established conversation into a tracker-backed specification. |
| [to-tickets](skills/to-tickets/SKILL.md) | Split an approved spec into tickets with explicit dependencies. |
| [plan-spec](skills/plan-spec/SKILL.md) | Shared local plan format, lifecycle, and grants. |
| [plan-add](skills/plan-add/SKILL.md) | Capture a request as a project-local draft. |
| [plan-write](skills/plan-write/SKILL.md) | Call to-spec on settled decisions and move the draft folder to next. |
| [plan-dispatch](skills/plan-dispatch/SKILL.md) | Launch a separate plan worker or execute its approved ticket graph. |
| [plan-status](skills/plan-status/SKILL.md) | Read plan, worker, and PR status without writes. |
| [plan-sync](skills/plan-sync/SKILL.md) | Reconcile delivery evidence and close verified outcomes. |
| [plan-retro](skills/plan-retro/SKILL.md) | Propose lessons from selected outcomes and authorized history. |
| [init-ayvbrg-skills](skills/init-ayvbrg-skills/SKILL.md) | Set up or repair the repository's agent context map and tracker contracts. |
| [wayfinder](skills/wayfinder/SKILL.md) | Map unresolved decisions for work too large or uncertain for one session. |
| [wizard](skills/wizard/SKILL.md) | Build a guided script for steps only the user can perform. |
| [grill-with-docs](skills/grill-with-docs/SKILL.md) | Interview the user about a design and record settled terms and qualifying ADRs. |
| [grilling](skills/grilling/SKILL.md) | Interview the user to stress-test a plan, decision, or idea. |
| [domain-modeling](skills/domain-modeling/SKILL.md) | Refine domain terms, relationships, glossaries, and architectural decisions. |
| [improve-codebase-architecture](skills/improve-codebase-architecture/SKILL.md) | Find and compare module-deepening opportunities before implementation. |
| [automate-me](skills/automate-me/SKILL.md) | Create or update a personal mode from the user's working preferences. |
| [research](skills/research/SKILL.md) | Investigate public sources and maintain reusable evidence in the shared research vault. |
| [exa-web-search](skills/exa-web-search/SKILL.md) | Search current web sources and retrieve known pages through Exa. |
| [context7-docs](skills/context7-docs/SKILL.md) | Retrieve current library, framework, SDK, or API documentation. |
| [access-production-data](skills/access-production-data/SKILL.md) | Inspect or operate production data under bounded access rules and explicit write restrictions. |
| [genmedia](skills/genmedia/SKILL.md) | Discover and run fal.ai media endpoints through the genmedia CLI. |
| [delegate](skills/delegate/SKILL.md) | Dispatch a bounded assignment, select its runner, and accept its result. |

Research handles routine lookups directly from primary sources. For saved research, it resolves its vault through `RESEARCH_VAULT`, with the fallback defined in [Research](skills/research/SKILL.md#resolve-the-vault). The vault's own instructions govern storage. Reusable public findings are saved automatically when worth keeping; private repository material stays out of the vault.

### Principles

The [mode's principle index](skills/ayvbrg-mode/SKILL.md#principles) contains their triggers. Each linked skill owns the principle and its reasoning. These summaries are navigation aids.

| Principle | Applies to |
| --- | --- |
| [Foundational thinking](skills/principle-foundational-thinking/SKILL.md) | Shared foundations before dependent work and coherent increments. |
| [Laziness protocol](skills/principle-laziness-protocol/SKILL.md) | Deletion, simpler implementations, and unnecessary coordination. |
| [Minimize reader load](skills/principle-minimize-reader-load/SKILL.md) | Indirection, hidden state, duplicated rules, and diff complexity. |
| [Redesign from first principles](skills/principle-redesign-from-first-principles/SKILL.md) | A requirement that changes the design's intended shape. |
| [Experience first](skills/principle-experience-first/SKILL.md) | User, API-consumer, and maintainer experience. |
| [Exhaust the design space](skills/principle-exhaust-the-design-space/SKILL.md) | Novel designs without a local precedent. |
| [Type system discipline](skills/principle-type-system-discipline/SKILL.md) | Data shapes and invariants before logic. |
| [Boundary discipline](skills/principle-boundary-discipline/SKILL.md) | Validation and adapters at system boundaries. |
| [Make operations idempotent](skills/principle-make-operations-idempotent/SKILL.md) | Retries, startup, cleanup, and partial execution. |
| [Separate before serializing shared state](skills/principle-separate-before-serializing-shared-state/SKILL.md) | Concurrent writers and ownership of mutable state. |
| [Prove it works](skills/principle-prove-it-works/SKILL.md) | Direct behavior checks and acceptance of delegated work. |
| [Fix root causes](skills/principle-fix-root-causes/SKILL.md) | The mechanism behind a bug, regression, or workaround. |
| [Guard the context window](skills/principle-guard-the-context-window/SKILL.md) | Bulk reads, bounded delegation, and large outputs. |
| [Never block on the human](skills/principle-never-block-on-the-human/SKILL.md) | Reversible execution choices within established authorization. |
| [Encode lessons in structure](skills/principle-encode-lessons-in-structure/SKILL.md) | Repeated corrections that belong in types, checks, or tools. |

## Delegation and model selection

[Delegate roles](skills/ayvbrg-mode/references/delegates.md) is the source of truth for model IDs, effort settings, and runners. Plan dispatcher starts a separate session. The other roles supply bounded delegates, including the Implementer and two independent Reviewers.

| Work | Role selection |
| --- | --- |
| Simple How | One Heavy reasoning delegate explores and explains. |
| Complex How | Cheap explorers cover separate angles; Heavy reasoning combines their findings. |
| Default Why | One Heavy reasoning investigator covers its assigned source set; the parent synthesizes. |
| Full source panel in Why | One Heavy reasoning investigator per available category, followed by a Heavy reasoning synthesizer. |
| Feature implementation | Heavy reasoning, as specified by Feature. |
| Plan-dispatch worker session | Plan dispatcher. |
| Plan-dispatch implementation and fixes | Implementer. |
| Arena candidates | Diversity panel unless the caller supplies delegate specifications. |
| Interrogate ordinary review | The current agent reviews the whole target and returns one combined verdict. |
| Interrogate adversarial review and Plan-dispatch review | Both Reviewers rows, with the same candidate and brief. |
| Bulk transcript mining | Fast miner. |
| New delegated research in Research | Cheap explorer. |

[Delegate](skills/delegate/SKILL.md) owns native dispatch, CLI fallback, acceptance, and lifecycle cleanup. Codex delegates use `fork_turns: "none"` and self-contained briefs. Every delegate is a leaf. The main agent owns further dispatch, integration, and acceptance. Concurrent writers have separate worktrees and explicit file ownership.

The [Codex subagent reference](skills/delegate/SKILL.md#codex-subagents) includes the verified GLM and DeepSeek router IDs, supported effort selection, and naming convention. Muse Spark is excluded. A model's presence in the app picker alone does not establish native subagent support.

An unavailable runner is substituted automatically. A failed reviewer receives a fresh substitute so the required number of independent assessments can complete. The report names the requested and actual models, effort, reason, and any loss of model diversity. Same-family substitutes retain separate contexts. If no suitable substitute can run, the review remains incomplete. [The shared fallback policy](skills/delegate/SKILL.md#choose-the-runner) preserves controlled-comparison constraints and distinguishes review failures from candidate dropouts.

CI-watcher and Comment Sicko use their own definitions under [agents](agents). Their fixed model settings are separate from the role registry. Comment Sicko cleans task changes before review, including in Plan-dispatch and for documentation or configuration changes. Review-only tasks do not invoke it. It returns unresolved evidence questions to the main agent, which owns How and Why dispatch. A publishing leaf receives the completed cleanup and review results with its candidate.

## Configuration maintenance

For a repeat review, run [Agent config audit](skills/ayvbrg-mode/playbooks/agent-config-audit.md). It covers the source and installed configuration, saved decisions, all skill and rule documents, UI metadata, model routing, and independent findings. An audit-only request leaves proposals unapplied; a cleanup request applies approved changes. The playbook reports what was inspected, tested, retained, deferred, published, and activated.

A skill entrypoint lives at `skills/<name>/SKILL.md`. Its frontmatter contains the invocation name, trigger description, and any invocation restrictions. The adjacent `agents/openai.yaml` supplies the UI name, short description, default prompt, dependencies, and implicit-invocation policy when present.

A playbook belongs under `skills/ayvbrg-mode/playbooks/` and needs a matching route in the mode. Supporting references belong with their skill and load when the relevant condition applies. Markdown links resolve from the file that contains them.

| Change | Files to check together |
| --- | --- |
| Rename, add, or remove a skill. | Entrypoint, UI metadata, callers, and this catalog. |
| Change a playbook. | Bundled file, mode route, README example, and repository-extension convention. |
| Change a model or effort. | Delegate registry or named role definition, its callers, and any examples that name the model. |
| Change a global boundary. | Owning rule, affected workflows, and installed copies after activation. |
| Change installation targets. | Link script, bootstrap link and copy maps, Home Manager, and installation reference above. |

[Writing for agents](skills/writing-for-agents/SKILL.md) owns instruction structure and context pointers. [Technical writing](skills/technical-writing/SKILL.md) and [Unslop](skills/unslop/SKILL.md) guide the prose. Prose paragraphs use normal lines without a fixed source-line width; code, tables, and intentional Markdown line breaks keep their structure.

For a checkout review, the relevant checks include local link and anchor resolution, catalog completeness, frontmatter and UI agreement, and `git diff --check`. Installer `check` commands compare the selected checkout with the active installation; unactivated worktree changes can therefore report drift. A structural check does not establish that a model followed every workflow correctly.

## Origins

This is a locally adapted configuration. Upstream material informs the design; the files in this checkout define the current behavior.

`show-me`, `visual-pr`, and `design-control-loop` are imported from [HumanLayer skills](https://github.com/humanlayer/skills). Each directory includes the upstream MIT license and supporting files.

- [Cursor pstack](https://github.com/cursor/plugins/tree/main/pstack).
- [Matt Pocock's skills](https://github.com/mattpocock/skills).
- [Eric Provencher's article on GPT-6 Astra skills and prompts](https://x.com/pvncher/status/2095991462416490862).
- [Anthropic's context-engineering article](https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models).
- [OpenAI's harness-engineering article](https://openai.com/index/harness-engineering/).
