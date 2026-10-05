# Agent configuration reference

See [the usage guide](README.md) for task prompts and the editable model table.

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
| [Global instruction map](AGENTS.md) | Copied to `~/.local/state/dotfiles/AGENTS.md`; `~/.codex/AGENTS.md`, `~/.claude/CLAUDE.md`, and the shared `~/.agents/AGENTS.md` path link to that copy. | Refresh through the link script or full activation after edits. |
| [Rules](rules) and [skills](skills) | Directory symlinks at `~/.agents/rules`, `~/.agents/skills`, and `~/.claude/skills`. | Edits in the linked checkout are visible through the links. |
| [Codex roles](agents/codex) | Regular file copies under `~/.codex/agents`. | Refresh after role edits. Codex role files are copied rather than symlinked. |
| [Claude Code agents](agents/claude-code) | Symlinks for Ayvbrg Agent, CI Watcher, and Comment Sicko under `~/.claude/agents`. | Edits in the linked checkout are visible through the links. Delegate sets model and effort for CLI calls; direct Claude use inherits session settings. |

The script refuses to replace a regular file at a symlink destination. Its managed copy destinations are refreshed as regular files. The exact target list lives in the script.

Provider-prefixed model IDs are resolved by [Delegate](skills/delegate/SKILL.md) against the active native or CLI catalog.

Re-run installation after adding a managed target or changing a copied file. Updating the source checkout alone does not refresh the copied instruction map or Codex roles. Claude Code's linked agent and skills update with the checkout.

This repository does not define a separate T3 Code installation target. T3's selected agent backend determines which installed instructions and skills it can use. The [transcript rule](rules/transcripts.md) separately documents T3's history store.

## Runtime and source ownership

Affected skills contain their CLI adaptations in place. They call [Delegate](skills/delegate/SKILL.md) for subagent transport and read [the model table](skills/ayvbrg-mode/references/delegates.md). They preserve the upstream role counts, review criteria, and task stopping points.

The [Codex role files](agents/codex) and [Claude Code agent files](agents/claude-code) define Ayvbrg Agent, CI Watcher, and Comment Sicko. Claude Code's definitions leave model and effort to Delegate, as does Codex Ayvbrg Agent. Codex CI Watcher and Comment Sicko retain their explicit Luna settings. Multi-phase planning uses Ayvbrg Agent for bounded exploration; other playbook workers read ayvbrg-mode directly.

[Transcripts](rules/transcripts.md) owns scoped history access. [Browser tools](skills/ayvbrg-mode/references/browser-tools.md) supplies native browser and desktop verification. [Skill dispatch](rules/skills.md) resolves skill names. Installed plugin skills and system skills remain outside this repository catalog.

The core is based on [upstream pstack](https://github.com/cursor/plugins/tree/53e579f1481697931fc44f5445171397cfa2b24b/pstack), with Codex-specific adaptations in place. Local `.plans` planning replaces pstack's agent-store plans; Cursor bot routines remain excluded. Transport helpers and the utilities below are local additions, not upstream copies.

## Upstream core skills

| Skill | Description |
| --- | --- |
| [architect](skills/architect/SKILL.md) | Use for architecture design requests or a choice among materially different types, interfaces, or module boundaries. |
| [arena](skills/arena/SKILL.md) | Spawn N parallel candidates at the same task, pick a base, graft the strongest parts of the losers into it. Use for /arena, 'arena this', 'throw it in the arena', or when one attempt at a non-trivial artifact would lock in the wrong shape. |
| [automate-me](skills/automate-me/SKILL.md) | Use for automate me or requests to capture, create, update, or refresh a repeatable workflow as an agent playbook. Produces a discoverable playbook from the current task and user conventions. |
| [ayvbrg-help](skills/ayvbrg-help/SKILL.md) | Help with this agent catalog: setup, starting ayvbrg-mode, which skill, playbook, or principle fits a task, and repairing a run that went wrong. Use for /ayvbrg-help or a how-do-I question about these skills. A request to do work goes to ayvbrg-mode. |
| [ayvbrg-mode](skills/ayvbrg-mode/SKILL.md) | ayvbrg's agent style for concise, detailed responses, deliberate subagents, unslopped prose, simple code, and verified work. Use for ayvbrg, /ayvbrg-mode, or requests to work in this style. |
| [benchmark-checklist](skills/benchmark-checklist/SKILL.md) | Vet measured performance before reporting or acting on it. |
| [blast-radius](skills/blast-radius/SKILL.md) | Find what a change could break somewhere else before it ships, beyond the diff, and prove the one fact it's safe because of by running real code instead of writing it up. Use for 'blast radius of X', 'what could this break', or reviewing a small diff you don't trust. |
| [bro](skills/bro/SKILL.md) | Restate the last message in plain human language, with no jargon. |
| [correct](skills/correct/SKILL.md) | Use for /correct to find recurring agent mistakes and prevent them through architecture, types, lint checks, or tests. |
| [create-verification-skill](skills/create-verification-skill/SKILL.md) | Use when asked to create a project verification skill, or when repeated app verification needs a reusable control workflow. |
| [figure-it-out](skills/figure-it-out/SKILL.md) | Design an auditable playbook when no narrower one fits: a large migration, an ambitious multi-part change, or work a human reviews after stepping away. Scales rigor to the task, runs a hypothesis loop, and logs decisions via show-me-your-work. Use for /figure-it-out, 'figure it out', a large migration, or when no narrower playbook applies. |
| [how](skills/how/SKILL.md) | Use for code walkthroughs, runtime-flow explanations, or unresolved placement, ownership, and layering questions. Use why for rationale. |
| [interrogate](skills/interrogate/SKILL.md) | Use for "interrogate", "adversarial review", "multi-model review", "challenge this", "stress test this code", "find blind spots", or "tear this apart". Reviews in the parent by default; explicit adversarial mode uses two independent reviewers. |
| [maintain-verification-skill](skills/maintain-verification-skill/SKILL.md) | Periodic pass that keeps a project's verification skill and feature map honest: parallel source readers per feature, one live session driving every feature, at most one PR of proven corrections. Use for /maintain-verification-skill or "audit the verify skill". |
| [no-comments](skills/no-comments/SKILL.md) | Spawn Comment Sicko, fix accepted findings, and offer encodings for claimed constraints. |
| [principle-attack-the-premise](skills/principle-attack-the-premise/SKILL.md) | Apply when two or more fixes that share one premise have failed the same gate. Take a census of which actors hold the imbalance before the next fix, then question the premise instead of writing another fix that assumes it. |
| [principle-boundary-discipline](skills/principle-boundary-discipline/SKILL.md) | Apply when wiring validation, error handling, or framework adapters. Concentrate guards at system boundaries (CLI, config, network, external APIs); trust internal types and keep business logic in pure functions. |
| [principle-build-the-lever](skills/principle-build-the-lever/SKILL.md) | Use for repetitive edits, reproducible analysis, or verification that needs a reusable tool. |
| [principle-encode-lessons-in-structure](skills/principle-encode-lessons-in-structure/SKILL.md) | Apply when you catch yourself writing the same instruction a second time, or notice a recurring correction. Encode the rule as a lint, metadata flag, runtime check, or script instead of more text. |
| [principle-exhaust-the-design-space](skills/principle-exhaust-the-design-space/SKILL.md) | Apply when facing a novel UI interaction or architectural decision with no precedent in the codebase. Build 2-3 competing prototypes and compare side by side before committing. |
| [principle-experience-first](skills/principle-experience-first/SKILL.md) | Apply when product, UX, or feature-scope tradeoffs come up. Choose user delight over implementation convenience; ship fewer polished features over more rough ones. |
| [principle-explain-the-number](skills/principle-explain-the-number/SKILL.md) | Check what limits a measured result and whether it measured the intended work. |
| [principle-fix-root-causes](skills/principle-fix-root-causes/SKILL.md) | Apply when debugging. Trace each symptom to its root cause and fix it there; reproduce first, ask why until you reach it, resist nil-check guards that silence crashes. |
| [principle-foundational-thinking](skills/principle-foundational-thinking/SKILL.md) | Apply before writing logic: choosing core types and data structures, sequencing scaffold-vs-feature work, asking what concurrent actors share. Get the data structures right so downstream code becomes obvious. |
| [principle-guard-the-context-window](skills/principle-guard-the-context-window/SKILL.md) | Apply when context is filling up: large outputs, long files, repeated reads, fan-out planning. Route bulk to subagents; keep summaries in the main thread, not raw payloads. |
| [principle-laziness-protocol](skills/principle-laziness-protocol/SKILL.md) | Apply when refactoring, evaluating diff size, or tempted to add abstractions, layers, or signal threading. Bias toward deletion and the smallest change that solves the problem. |
| [principle-make-operations-idempotent](skills/principle-make-operations-idempotent/SKILL.md) | Apply when designing commands, lifecycle steps, or processing loops that run amid crashes, restarts, and retries. Converge to the same end state regardless of partial prior runs. |
| [principle-migrate-callers-then-delete-legacy-apis](skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | Apply when introducing a new internal API while old callers still exist. Migrate callers and delete the old API in the same wave instead of preserving compatibility layers. |
| [principle-minimize-reader-load](skills/principle-minimize-reader-load/SKILL.md) | Apply when reviewing or shaping code that's hard to trace. Count layers between question and answer, and hidden state in the reader's head; collapse one-caller wrappers and shrink mutable scope. |
| [principle-model-the-domain](skills/principle-model-the-domain/SKILL.md) | Apply when writing stateful logic, or when code branches a lot or repeats a shape assumption across files. Encode the domain in a structure instead of scattered conditionals. |
| [principle-never-block-on-the-human](skills/principle-never-block-on-the-human/SKILL.md) | Use when deciding whether to proceed, ask for input, or stop during requested work. |
| [principle-outcome-oriented-execution](skills/principle-outcome-oriented-execution/SKILL.md) | Apply during planned rewrites and migrations with explicit phase boundaries. Converge on the target architecture; don't preserve smooth intermediate states with throwaway compatibility code. |
| [principle-prove-it-works](skills/principle-prove-it-works/SKILL.md) | Use when choosing verification for a change or checking an artifact before declaring completion. |
| [principle-redesign-from-first-principles](skills/principle-redesign-from-first-principles/SKILL.md) | Apply when integrating a new requirement into an existing design. Redesign as if the requirement had been a foundational assumption from day one, instead of bolting it on. |
| [principle-separate-before-serializing-shared-state](skills/principle-separate-before-serializing-shared-state/SKILL.md) | Apply when concurrent actors might write to the same file, branch, key, or state object. Eliminate the sharing first; serialize structurally only when one shared writer is a real invariant. |
| [principle-sequence-verifiable-units](skills/principle-sequence-verifiable-units/SKILL.md) | Apply to multi-step work (sweeps, migrations, runs of similar edits) and to how you stack commits and PRs. Break work into small units that each end in a verifiable state, check each before the next, and order delivery so the sequence proves itself to a reviewer. |
| [principle-subtract-before-you-add](skills/principle-subtract-before-you-add/SKILL.md) | Apply when sequencing an addition, refactor, or rewrite. Remove dead code, redundant validators, and stub references first, then build on the simpler base. |
| [principle-test-behavior-not-implementation](skills/principle-test-behavior-not-implementation/SKILL.md) | Apply when you write, change, or keep a test. Call the code the way its users do and assert the result they observe against a literal expected value. If the test would still pass when every imported function returns undefined, rewrite the assertion or delete the test. |
| [principle-type-system-discipline](skills/principle-type-system-discipline/SKILL.md) | Apply when designing types, reviewing a function signature, or writing code in any statically-typed language. Make illegal states unrepresentable, brand semantic primitives, parse external data at boundaries, refuse to lie to the compiler, exhaust variants, derive from authoritative schemas. |
| [recall](skills/recall/SKILL.md) | Reconstruct your recent working context from your own chat history, live state, and the shared record (user reports, prior fixes, incidents), then hand back a tight current-state brief. Use for 'recall my work on X', 'catch me up', 'what have I been working on', 'where did I leave off', before starting or resuming work. |
| [reflect](skills/reflect/SKILL.md) | Spawn three parallel review subagents over the active transcript, surface learnings, and route each to a concrete edit on an existing skill. Use when the user says reflect. |
| [show-me-your-work](skills/show-me-your-work/SKILL.md) | Keep a reviewable decision trail for long-running or unattended work: a TSV log with one row per decision (what, why, evidence, result). Local by default; commit it when a reviewer needs the trail to trust the result. Use for /show-me-your-work, autonomous or multi-phase runs, or work a human reviews after stepping away. |
| [swarm](skills/swarm/SKILL.md) | Fan out N parallel workers, drain them, and return one report. Use for /swarm, 'swarm this', or parallel coverage, races, gauntlets, and exploration. |
| [tdd](skills/tdd/SKILL.md) | Use only when the user explicitly asks for TDD, a failing test, or a regression test, OR when the bug has an obvious cheap local test target. Skip when the test path is unclear, expensive, integration-heavy, or not requested. |
| [teach](skills/teach/SKILL.md) | Explain a body of work plainly so a person actually understands it. Runs the `how` and `why` skills and weaves what they find into one clear explanation. Use for 'teach me this', 'help me really understand X', 'explain this change or subsystem to me'. |
| [technical-writing](skills/technical-writing/SKILL.md) | Layered technical-writing standard: Diátaxis structure, Google developer style sentences, STE instruction rules, Global English syntax. Use for /technical-writing or when writing or reviewing docs, RFCs, readmes, PR descriptions, or commit messages. |
| [unslop](skills/unslop/SKILL.md) | Cut AI tells from any writing. Must always apply. |
| [why](skills/why/SKILL.md) | Use for 'why does X work this way', 'why we picked Y', design rationale, regressions, postmortems, or data-backed thresholds. Discovers available MCPs and queries each evidence category (source control, issue tracker, long-form docs, real-time chat, infrastructure observability, error tracking, product analytics warehouse) in parallel, then returns a cited read on decisions and tradeoffs. Use how for runtime behavior. |

## Local utilities

[access-production-data](skills/access-production-data/SKILL.md), [agent-browser](skills/agent-browser/SKILL.md), [commit-push](skills/commit-push/SKILL.md), [context7-docs](skills/context7-docs/SKILL.md), [delegate](skills/delegate/SKILL.md), [deslop](skills/deslop/SKILL.md), [exa-web-search](skills/exa-web-search/SKILL.md), [handoff](skills/handoff/SKILL.md), [make-pr-easy-to-review](skills/make-pr-easy-to-review/SKILL.md), [research](skills/research/SKILL.md), [show-me](skills/show-me/SKILL.md), [writing-for-agents](skills/writing-for-agents/SKILL.md).

## Local planning skills

[plan-spec](skills/plan-spec/SKILL.md) defines the `.plans` contract. [plan-init](skills/plan-init/SKILL.md), [plan-add](skills/plan-add/SKILL.md), [plan-write](skills/plan-write/SKILL.md), [plan-status](skills/plan-status/SKILL.md), [plan-sync](skills/plan-sync/SKILL.md), and [plan-retro](skills/plan-retro/SKILL.md) run its lifecycle. The [Autopilot playbooks](skills/ayvbrg-mode/SKILL.md#playbooks) execute plans through their [shared reference](skills/ayvbrg-mode/references/execute-plan.md). [setup-ayvbrg-skills](skills/setup-ayvbrg-skills/SKILL.md) prepares a workspace. [to-spec](skills/to-spec/SKILL.md) and [to-tickets](skills/to-tickets/SKILL.md) write the settled contract and tickets.

## Playbooks

- [authoring-a-skill](skills/ayvbrg-mode/playbooks/authoring-a-skill.md)
- [autonomous-run](skills/ayvbrg-mode/playbooks/autonomous-run.md)
- [autopilot-stack](skills/ayvbrg-mode/playbooks/autopilot-stack.md)
- [orchestrate](skills/ayvbrg-mode/playbooks/orchestrate.md)
- [autopilot-full](skills/ayvbrg-mode/playbooks/autopilot-full.md)
- [babysit](skills/ayvbrg-mode/playbooks/babysit.md)
- [bug-fix](skills/ayvbrg-mode/playbooks/bug-fix.md)
- [eval](skills/ayvbrg-mode/playbooks/eval.md)
- [feature](skills/ayvbrg-mode/playbooks/feature.md)
- [hillclimb](skills/ayvbrg-mode/playbooks/hillclimb.md)
- [implement-spec](skills/ayvbrg-mode/playbooks/implement-spec.md)
- [investigation](skills/ayvbrg-mode/playbooks/investigation.md)
- [multi-phase-plan](skills/ayvbrg-mode/playbooks/multi-phase-plan.md)
- [opening-a-pr](skills/ayvbrg-mode/playbooks/opening-a-pr.md)
- [pause-safely](skills/ayvbrg-mode/playbooks/pause-safely.md)
- [perf-issue](skills/ayvbrg-mode/playbooks/perf-issue.md)
- [autopilot](skills/ayvbrg-mode/playbooks/autopilot.md)
- [prototype](skills/ayvbrg-mode/playbooks/prototype.md)
- [refactoring](skills/ayvbrg-mode/playbooks/refactoring.md)
- [runtime-forensics](skills/ayvbrg-mode/playbooks/runtime-forensics.md)
- [session-pickup](skills/ayvbrg-mode/playbooks/session-pickup.md)
- [shipping](skills/ayvbrg-mode/playbooks/shipping.md)
- [trace-forensics](skills/ayvbrg-mode/playbooks/trace-forensics.md)
- [visual-parity](skills/ayvbrg-mode/playbooks/visual-parity.md)
- [worktree-cleanup](skills/ayvbrg-mode/playbooks/worktree-cleanup.md)

## Attribution

Pstack is copied under [its MIT license](PSTACK-LICENSE). `show-me` retains its HumanLayer attribution and license in its directory. The manifest distinguishes source identity from transport adaptations.

Selected imports through `4e5b1cf2ccb0ea3716f08c8ee0a5856b5ab93536` and local adaptations are recorded in [the catalog provenance](README.md#selective-upstream-updates). Measurement workflows use [benchmark-checklist](skills/benchmark-checklist/SKILL.md) and [principle-explain-the-number](skills/principle-explain-the-number/SKILL.md).
