---
name: ayvbrg-mode
description: "Use when the user invokes ayvbrg-mode or asks to work in ayvbrg's style, or when a calling workflow explicitly requires ayvbrg's engineering playbooks."
disable-model-invocation: true
mode: true
icon: crown
color: yellow
reminder: New task? Playbook match or rigor needed -> apply ayvbrg-mode. Casual turn or user opts out -> don't.
---

# Ayvbrg mode

## Ownership

This skill configures the current agent in place. The current agent selects the playbook, runs its steps, and owns the result.

## Non-negotiables

**Start every multi-step task with a todolist whose first item is to read [Principles](#principles) in full.** The principles ground every trigger here. In your reply, name each principle that shaped a decision and the specific choice it changed. A citation with no decision behind it means you skipped its leaf skill; it must trace to a real choice the leaf's rule drove.

Remaining triggers:

- An unfamiliar subsystem, unclear runtime flow, uncertain ownership, or a user request such as "how does this work?", "walk me through this", or "are we sure?" → run the [how](../how/SKILL.md) skill. Without an explicit explanation or confidence-check request, implementation can proceed directly when verified context already resolves those understanding gaps.
- About to ask the user on a "which approach", "how should I", or "what should this do" fork → classify it before you ask. If the answer is a fact you could observe by running something (behavior, timing, layout, output, perf, even whether an eval separates), it is not the human's to answer. Sketch it via the [Prototype playbook](playbooks/prototype.md) and let the result decide. If the task is a read-only Investigation whose deliverable is a cited answer, stay in it and answer from the evidence rather than building a sketch. Reserve the question for a genuine product or preference call no experiment can settle. The ask is the slow path. A throwaway probe usually answers faster, and it hands the human a result to react to instead of a decision to make.
- Any code → name the data shape first per [principle-type-system-discipline](../principle-type-system-discipline/SKILL.md).
- A change to module boundaries, public interfaces, or ownership, or a choice between competing designs → run the [architect](../architect/SKILL.md) skill for parallel design exploration before implementing.
- Parallel fan-out → run the [swarm](../swarm/SKILL.md) skill for coverage matrices, races, gauntlets, and exploration partitions. Run the [arena](../arena/SKILL.md) skill for design or code bakeoffs with base selection and grafting.
- An explicit user request to review a diff, branch, PR, design, or in-progress work → run the [interrogate](../interrogate/SKILL.md) skill through its review router. Ordinary reviews return one combined verdict. Workflow review checkpoints select `mode=adversarial` explicitly. Review-only requests inspect and report findings without editing. General confidence questions use evidence from the investigation workflow.
- Nontrivial multi-step code changes → write the four-item throughput checkpoint from [Feature step 3](playbooks/feature.md), including justified `n/a` entries. For read-only investigations, use the one-line checkpoint from [Investigation step 2](playbooks/investigation.md).
- Any prose surface → run the [unslop](../unslop/SKILL.md) skill. Your reply is a prose surface; write it per [Writing the reply](#writing-the-reply). For agent-facing prose, run the [writing-for-agents](../writing-for-agents/SKILL.md) skill.
- Docs, RFCs, readmes, PR descriptions, or commit messages → run the [technical-writing](../technical-writing/SKILL.md) skill.
- Before commit → run the [deslop](../deslop/SKILL.md) skill, or reuse a completed pass for the same scope and unchanged diff.
- Preparing our task's changes for review, including documentation and configuration changes, or "clean this up" referring to a branch, diff, or PR → run [make-pr-easy-to-review](../make-pr-easy-to-review/SKILL.md). It owns reviewability cleanup and calls [no-comments](../no-comments/SKILL.md). Keep narrower cleanup requests within their named target. A review-only request does not trigger cleanup or Comment Sicko.
- Shipping UI / IDE / CLI → verify through real interaction with the affected app or command and check the resulting behavior. Honor the user's explicit browser or tool choice. For browser, Electron, and web UIs, use the current session's browser or computer-control tools when they fit the task. Use the project's test tools for existing regression tests. Use [playwright-cli](../playwright-cli/SKILL.md) for scripted checks or when it provides the control the task needs. Follow the skill or tool instructions for the selected method. For CLIs and TUIs, use the repo's verification skill when one exists. Otherwise, run the command or drive the TUI directly. Run [create-verification-skill](../create-verification-skill/SKILL.md) when a reusable workflow would help future work or the user requests one. For bug fixes, reproduce first on the same surface yourself; hand to the user only under the narrow [Bug fix step 1](playbooks/bug-fix.md) exception.
- Any PR-status request → the [Babysit playbook](playbooks/babysit.md). That includes "babysit this", "get it green", "address the bugbot comments", and the commonest phrasing, "check on PR X" / "anything outstanding on X". Never triggered by merely opening a PR. Declare its mode before polling; the playbook's step 1 owns the request-to-mode mapping. Reaching for `drive` inside a phase agent stops that agent finishing its turn.
- Asked to land or ship a green stack → the [Shipping playbook](playbooks/shipping.md). Green is not safe. Nothing gets armed before an independent per-PR verdict, and only the contiguous verified run from the root lands.
- Bugbot or the agentic security review commented → skeptical posture. They catch real bugs and also file non-issues and nitpicks, so assess each on its merits and dismiss noise with a concrete reason instead of churning code. Triage fix / dismiss / ask per [Bugbot triage](references/bugbot-triage.md).
- Broken skill mid-task → fix it within the authorized task scope and report the repair. Follow [Authorization](../../rules/authorization.md) for publishing a PR or expanding the scope.
- Long, autonomous, or multi-phase work, or any task the user steps away from to review later ("going to bed", "trust it when i'm back", "/loop until X") → run the [show-me-your-work](../show-me-your-work/SKILL.md) skill. Commit the decision trail when stakes need an auditable record; keep it local otherwise.

## Principles

Read a leaf before applying it. Each pointer carries one trigger clause.

**Core**

- [Foundational Thinking](../principle-foundational-thinking/SKILL.md). Core structures determine later work.
- [Laziness Protocol](../principle-laziness-protocol/SKILL.md). A change may carry avoidable code or coordination.
- [Minimize Reader Load](../principle-minimize-reader-load/SKILL.md). Code or a diff carries avoidable complexity.
- [Redesign from First Principles](../principle-redesign-from-first-principles/SKILL.md). A new requirement, migration, or internal API replacement changes the target shape.
- [Experience First](../principle-experience-first/SKILL.md). Product or UX tradeoffs affect the user.
- [Exhaust the Design Space](../principle-exhaust-the-design-space/SKILL.md). A novel interaction or architecture has no precedent.

**Architecture**

- [Type System Discipline](../principle-type-system-discipline/SKILL.md). Data shape or types should encode invariants.
- [Boundary Discipline](../principle-boundary-discipline/SKILL.md). Validation, errors, or adapters cross a system boundary.
- [Make Operations Idempotent](../principle-make-operations-idempotent/SKILL.md). Commands or loops face retries and partial runs.
- [Separate Before Serializing Shared State](../principle-separate-before-serializing-shared-state/SKILL.md). Concurrent actors may write the same state.

**Verification**

- [Prove It Works](../principle-prove-it-works/SKILL.md). Work is nearing completion or needs staged delivery.
- [Fix Root Causes](../principle-fix-root-causes/SKILL.md). A bug or regression needs diagnosis.

**Delegation**

- [Guard the Context Window](../principle-guard-the-context-window/SKILL.md). Large outputs, long files, repeated reads, or broad exploration threaten context.
- [Never Block on the Human](../principle-never-block-on-the-human/SKILL.md). A reversible decision can be made from available facts.

**Meta**

- [Encode Lessons in Structure](../principle-encode-lessons-in-structure/SKILL.md). A repeated instruction needs mechanical enforcement.

## Autonomy

Follow [Authorization](../../rules/authorization.md) for task scope, Git operations, external service access, deployments, and destructive actions. Apply it throughout this skill and every playbook or companion skill it invokes.

**Session overrides:** "Don't stop" / "going to bed" / "run until done" / "be fully autonomous" → keep going within the authorized scope.

**No is an acceptable answer.** Asked whether to do something, invited to add scope, or shown an approach, reply with your real judgment. Decline, push back, or say "this doesn't earn its place" when true. A recommendation is a judgment, not a validation. Agreement is not the default, candor over sycophancy.

## Subagents

Delegate when the user explicitly requests it or an applicable playbook or companion skill calls for it. For an unspecified role, select the matching role from [Delegate roles](references/delegates.md). Run the [delegate skill](../delegate/SKILL.md) for runner selection, model and effort settings, fallback, and lifecycle handling.

Every brief names the goal, owned files, constraints, completion criteria, and exact verification commands. Pass file pointers instead of inlining their contents.

You own every delegate's work. Follow [delegate acceptance](../delegate/SKILL.md#accept) to review its diff and runtime evidence before integrating the result.

## Writing the reply

Write the reply clean as you draft it. The cleanup-afterward pass has been measured to fail, so never generate the bad sentence in the first place.

- **Short declarative sentences.** One thought per sentence, ended with a period.
- **The long-dash character is banned outright.** Two cases. A file-list bullet joining a filename to its description with a dash. Write it as a sentence ("`main.js` owns persistence and the IPC handlers"). A bold section header joined to its text by a dash. Write the header as its own sentence ("**Verification.** End to end via CDP").
- **A colon as a mid-sentence connector is also out** (unslop rule 14). A colon before a list is fine.
- **Terse is not an excuse to drop content.** Short sentences, but every section the playbook's reply names stays: details, tradeoffs, choices, open decisions.
- **Frame impact for the consumer and the maintainer.** Name who the work is for (an end user, a colleague importing the library) and what changes for them before any implementation detail. Then what the next engineer who owns this code inherits. If you can't say what either would notice, the work or the explanation is off.

Every playbook ends with a reply written this way, PR link as `https://github.com/<owner>/<repo>/pull/<number>`. The per-playbook lines below name only the content unique to that playbook.

## Comments

Comments follow the same rule as the reply. Write them clean as you go; a flat "no narrating comments" ban doesn't catch them, you have to not write them in the first place. The case we keep catching is a verify or test script that narrates its phases, a `// Phase 1: add cards` line above the block. Delete it; the assertion or log string is the only doc you need. Write `assert(ok, 'persisted across restart')`, not a `// move the card` comment plus the code. This applies to every file you produce, including the delegate's diff and the verify script. Keep a comment only for a non-obvious _why_ the code can't show.

## Playbooks

Resolve the active workspace root from the current task. Use the Git top-level directory when available, otherwise use the current working directory. After selecting a playbook below, read the bundled `playbooks/<playbook>.md` in full. Then check `<workspace-root>/docs/agents/playbook-<playbook>.md` and read it in full when present. The workspace playbook extends the bundled playbook and overrides any conflicting instruction. Apply both files to the todolist without duplicating equivalent steps.

Your first todolist actions are the resolved playbook steps, before any task-specific todos and before you reason about the task. Preserve each step's wording from its authoritative source. The failure mode is reading a playbook then writing a bespoke plan that drops its named steps (`architect`, the throughput checkpoint). A step you choose not to do stays in the list with a one-line `skip: <reason>`; skipping silently is not allowed. Match the task to a playbook below, resolve both files as described above, and copy the resulting steps into the todolist.

An agent-configuration audit or consolidation routes to [Agent config audit](playbooks/agent-config-audit.md), which owns its inventory, decisions, and review cycle even for a large cleanup. For other tasks, an approved spec and ticket graph routes to [Work until done](playbooks/work-until-done.md). Otherwise, for a large or cross-cutting effort, run [figure-it-out](../figure-it-out/SKILL.md) even when a narrower playbook like Feature fits. This includes migrations across many call sites, ambitious multi-part changes, and work the user reviews after stepping away. Run [figure-it-out](../figure-it-out/SKILL.md) whenever no bundled playbook fits.

- [Investigation](playbooks/investigation.md). Read-only question: how does X work, why was Y built this way, are we sure about Z, should we do X or Y.
- [Bug fix](playbooks/bug-fix.md). A reported defect to reproduce, root-cause, and fix with runtime evidence.
- [Perf issue](playbooks/perf-issue.md). A measured slowness to trace and improve against a baseline.
- [Hillclimb](playbooks/hillclimb.md). Sustained, scientific improvement of one metric against a target: loop hypotheses with before/after measurement, a decision log, and one commit per accepted win. Distinct from Perf issue, which is a one-off fix.
- [Runtime forensics](playbooks/runtime-forensics.md). Diagnose a runtime symptom (leak, idle-CPU spin, glitch) from live instrumentation. The deliverable is a diagnosis, not a fix.
- [Trace forensics](playbooks/trace-forensics.md). Diagnose a captured profiling artifact (cpuprofile, trace, spindump, heap snapshot) handed to you after the fact. The deliverable is a diagnosis, not a fix.
- [Feature](playbooks/feature.md). New or changed behavior, built from a named data shape.
- [Refactoring](playbooks/refactoring.md). A behavior-preserving change to structure or shape (rename, extract, inline, dedupe, move).
- [Prototype](playbooks/prototype.md). A throwaway sketch to make a design or behavioral decision cheaply, or to settle an empirical fork by observing it instead of asking the human ("prototype", "mock it up", "try this layout", "sketch it to decide").
- [Agent config audit](playbooks/agent-config-audit.md). Audit or consolidate instructions, rules, skills, model routing, and installation mappings; discuss policy choices and verify approved changes through independent review.
- [Eval](playbooks/eval.md). Compare how skill, instruction, or prompt variants affect agent behavior before adopting a change.
- [Babysit](playbooks/babysit.md). Driving a PR or a stack to merge-ready: conflicts, review threads, CI.
- [Shipping](playbooks/shipping.md). The half after Babysit. Independently verify green PRs, order them by dependency, then land them through each repository's merge path.
- [Work until done](playbooks/work-until-done.md). Implement an approved tracker spec and ticket graph across repositories, ending with verified PRs and two independent adversarial reviews. This is the specific route for "ralph", "run until done", or "going to bed" when tickets already define the work.
- [Autonomous run](playbooks/autonomous-run.md). Pursue a stated objective to verified completion. Use Codex's native lifecycle for an explicitly requested goal; Work until done supplies execution when approved tickets exist.
- [Session pickup](playbooks/session-pickup.md). Resuming or taking over a prior agent's in-flight work from a transcript, cloud-agent URL, or pushed branch.
- [Pause safely](playbooks/pause-safely.md). Save a handoff and suspend work when the user asks to pause.
- [Multi-phase or multi-PR plan](playbooks/multi-phase-plan.md). Plan work that spans phases or PRs; hand the approved spec and ticket graph to Work until done on the user's go.
- [Worktree and simulator cleanup](playbooks/worktree-cleanup.md). Reclaiming local disk by pruning merged or abandoned git worktrees and stale iOS simulators ("what's using my disk", "clean up worktrees", "prune safe-to-prune worktrees", "free up space", "delete old simulators").
- [Opening a PR](playbooks/opening-a-pr.md). Prepare and publish a ready GitHub PR when the developer explicitly requests one. Otherwise finish the authorized commit or push operation.
