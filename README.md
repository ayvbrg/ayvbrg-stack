# Agent skills

This directory holds the shared rules, skills, playbooks, and harness roles.
[`ayvbrg-mode`](skills/ayvbrg-mode/SKILL.md) is the entry point. It picks one
playbook, then loads companion skills and principles when their conditions
fire. Invoke any companion skill by name.

## Install the catalog

If this Mac already ran `./bootstrap.sh --apply`, Home Manager already linked
the catalog.

On any other machine, the git checkout must already exist. Pull, then run
[`link-agent-skills.sh`](../../link-agent-skills.sh). The script creates
symlinks. It does not install Nix or packages.

```bash
git pull
./link-agent-skills.sh
```

To inspect the links, run `./link-agent-skills.sh check`. The script refuses to
replace a path that exists and is not a symlink.

The skill root is a directory symlink, so `git pull` updates skill files in
place. `AGENTS.md` is a copy at `~/.local/state/dotfiles/AGENTS.md`, so rerun
the script after editing it or when a new target path is added.

## Start a task

1. Link the catalog with Home Manager or `./link-agent-skills.sh`.
2. Invoke [`ayvbrg-mode`](skills/ayvbrg-mode/SKILL.md) at the start of a task
   that needs rigor.

| Client | Invocation |
| --- | --- |
| Cursor or Claude Code | `/ayvbrg-mode <request>` |
| Codex | `$ayvbrg-mode <request>` or pick it from `/skills` |

Prompts in this guide use the Cursor form.

## Use ayvbrg-mode

When you invoke `ayvbrg-mode`, the agent does this:

1. Opens a todo list. The first item is reading the Principles section in
   [`skills/ayvbrg-mode/SKILL.md`](skills/ayvbrg-mode/SKILL.md).
2. Matches the task to a playbook and copies those steps into the list
   verbatim. A skipped step stays in the list with `skip: <reason>`.
3. Loads companion skills and principles as the steps fire.
4. Names who the work is for, what changed, and the PR URL in
   `https://github.com/<owner>/<repo>/pull/<number>` form.

The mode stays on across turns. It runs when a playbook matches or the task
needs rigor. It stays out of casual turns. To opt out, say you do not want
`ayvbrg-mode`.

Describe intent. Skill documents still say `Run the **<name>** skill`.
[`rules/skills.md`](rules/skills.md) maps that line to the client's native
invocation. If native dispatch is unavailable, it reads the resolved
`SKILL.md`.

Skills from pstack set `disable-model-invocation: true`. They do not start from
description matching. `ayvbrg-mode` is the router.

If `<workspace-root>/docs/agents/<playbook>.md` exists, it extends the bundled
playbook and wins on conflicts.

<details>
<summary>The twenty-four playbooks</summary>

| Playbook | For |
| --- | --- |
| [Investigation](skills/ayvbrg-mode/playbooks/investigation.md) | A read-only question. How does X work, why was Y built this way, are we sure. |
| [Bug fix](skills/ayvbrg-mode/playbooks/bug-fix.md) | Reproduce a defect, find the root cause, and fix it with runtime evidence. |
| [Perf issue](skills/ayvbrg-mode/playbooks/perf-issue.md) | Trace a measured slowness and improve it against a baseline. |
| [Hillclimb](skills/ayvbrg-mode/playbooks/hillclimb.md) | Improve one metric in a loop. Measure before and after. One commit per accepted win. |
| [Runtime forensics](skills/ayvbrg-mode/playbooks/runtime-forensics.md) | Diagnose a live symptom from instrumentation. Diagnosis only. |
| [Trace forensics](skills/ayvbrg-mode/playbooks/trace-forensics.md) | Diagnose a captured profile, trace, spindump, or heap snapshot. |
| [Feature](skills/ayvbrg-mode/playbooks/feature.md) | New or changed behavior, built from a named data shape. |
| [Refactoring](skills/ayvbrg-mode/playbooks/refactoring.md) | A behavior-preserving change to structure or shape. |
| [Prototype](skills/ayvbrg-mode/playbooks/prototype.md) | A throwaway sketch that settles a design by observing it. |
| [Visual parity](skills/ayvbrg-mode/playbooks/visual-parity.md) | Pixel-exact UI match between two implementations. |
| [Authoring a skill](skills/ayvbrg-mode/playbooks/authoring-a-skill.md) | Writing or editing a `SKILL.md`. |
| [Eval](skills/ayvbrg-mode/playbooks/eval.md) | Test how a skill or prompt change affects agent behavior before promoting it. |
| [Babysit](skills/ayvbrg-mode/playbooks/babysit.md) | Drive a PR or a stack to merge-ready. Conflicts, review threads, CI. Does not merge. |
| [Shipping](skills/ayvbrg-mode/playbooks/shipping.md) | Verify a green stack independently, then land the contiguous verified run. |
| [Work until done](skills/ayvbrg-mode/playbooks/work-until-done.md) | Implement an approved spec and ticket graph. One reviewed PR per repository. |
| [Autonomous run](skills/ayvbrg-mode/playbooks/autonomous-run.md) | Drive one long task to a checkable predicate with no ticket graph. |
| [Orchestrate](skills/ayvbrg-mode/playbooks/orchestrate.md) | A standing multi-day program. Many stacked PRs. Many subagents. |
| [Autopilot-full](skills/ayvbrg-mode/playbooks/autopilot-full.md) | Independent PRs to merged. One owner per PR. Root verifies each merge-ready head. |
| [Autopilot-stack](skills/ayvbrg-mode/playbooks/autopilot-stack.md) | Build and verify one linear stack. The operator lands it. |
| [Session pickup](skills/ayvbrg-mode/playbooks/session-pickup.md) | Resume a prior agent's in-flight work from a transcript, URL, or branch. |
| [Pause safely](skills/ayvbrg-mode/playbooks/pause-safely.md) | Suspend in-flight work so another agent can resume it without guessing. |
| [Multi-phase plan](skills/ayvbrg-mode/playbooks/multi-phase-plan.md) | Work that spans phases or stacked PRs. Spec and tickets first. No implementation. |
| [Worktree cleanup](skills/ayvbrg-mode/playbooks/worktree-cleanup.md) | Prune merged or abandoned git worktrees and stale iOS simulators. |
| [Opening a PR](skills/ayvbrg-mode/playbooks/opening-a-pr.md) | Invoked at the end of every other playbook. Shape commits and open the PR. Do not merge. |

</details>

### Pick a playbook when two fit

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
| Address Bugbot comments only. | Babysit, threads-only |
| Check whether a PR is green. | Babysit, check |
| Verify and land a green PR or stack. | Shipping |
| Finish one large task without stopping. | Autonomous run |
| Implement an approved spec and ticket graph. | Work until done |
| Coordinate a project that will outlive one agent session. | Orchestrate |
| Build, verify, and merge independent PRs autonomously. | Autopilot-full |
| Build a reviewed stack that the operator will land. | Autopilot-stack |

## Examples

Type `/ayvbrg-mode` at the start of a task and let it pick a playbook. Invoke a
companion skill by name when you already want that method.

| Task | Prompt |
| --- | --- |
| Bug fix | `/ayvbrg-mode this pr has a subtle bug where the scroll drifts every 750ms even when idle. repro first, then fix and verify.` |
| Perf | `/ayvbrg-mode a big list takes a second or two to load even though we virtualize. run a cpu trace and tell me why.` |
| Feature | `/ayvbrg-mode add resumable uploads. a cancelled upload should resume from its last confirmed chunk after restart.` |
| Prototype | `/ayvbrg-mode build two throwaway variants of the markdown renderer so we can compare. spawn an agent for each.` |
| Refactor | `/ayvbrg-mode replace the repeated provider switch statements with one registry. preserve behavior and prove the old and new outputs match.` |
| Multi-phase | `/ayvbrg-mode write an execution plan for migrating authentication across eight stacked prs. start with a spec and tickets. do not implement anything.` |
| Overnight run | `/ayvbrg-mode i'm going to bed. land the stack even if ci flakes. i want everything merged by morning.` |
| Work until done | `/ayvbrg-mode the approved spec and ticket graph are in docs/payments/. implement every ticket. do not stop until each repository has a reviewed pr.` |
| Babysit | `/ayvbrg-mode check on pr 123. anything outstanding?` |
| Babysit threads | `/ayvbrg-mode address the bugbot comments on pr 123. do not work on unrelated ci.` |
| Shipping | `/ayvbrg-mode the stack from #412 through #416 is green. verify each pr independently and land the safe part.` |
| Visual parity | `/ayvbrg-mode the row spacing is too tall when this flag is on. the second image is correct. repro and fix until it matches.` |
| Figure it out | `/ayvbrg-mode i'm stepping away. migrate every caller from the synchronous store to the new async one, keeping behavior identical.` |
| Investigation | `/ayvbrg-mode why does the sync worker save its cursor before dispatching callbacks? check the implementation and history. do not change code.` |
| How | `/how do we cancel runs? do we have an n+1 when we look up every run to cancel?` |
| Why | `/why is this feature flag not on yet?` |
| Architect | `design this instrumentation to be high signal with no false positives. /architect this first.` |
| Arena | `/arena take my prompt to the arena verbatim. i want to compare their proposals with yours.` |
| Swarm | `/swarm check every package under packages/ against its check.sh. one worker per package. one report.` |
| Interrogate | `/interrogate review this pr.` |
| TDD | `/tdd implement` |
| Unslop | `can we unslop and tighten the new changes?` |
| Reflect | `/reflect that took too long. capture what we learned so the next run doesn't repeat it.` |
| Show me your work | `/show-me-your-work keep a decision trail i can review when i'm back.` |
| Recall | `/recall rebuild where we left the payments migration.` |
| Blast radius | `/blast-radius what else could this retry-limit change break?` |
| Teach | `/teach walk me through how cancellation actually works in this repo.` |
| Pause | `/ayvbrg-mode pause safely. i need to restart the editor.` |

## Skills

[`ayvbrg-mode`](skills/ayvbrg-mode/SKILL.md) runs most of these when a step
needs them. Use the table when you want one skill directly.

<details>
<summary>All skills</summary>

| Skill | Use it when |
| --- | --- |
| [`ayvbrg-mode`](skills/ayvbrg-mode/SKILL.md) | Default entry point for any non-trivial task. |
| [`how`](skills/how/SKILL.md) | You want a walkthrough of how a subsystem works. |
| [`why`](skills/why/SKILL.md) | You want to know why something was built this way. |
| [`zoom-out`](skills/zoom-out/SKILL.md) | You want one explanation that combines how and why. |
| [`recall`](skills/recall/SKILL.md) | You are starting or resuming work and want current state rebuilt from chat history and the shared record. |
| [`blast-radius`](skills/blast-radius/SKILL.md) | A small-looking change might break something else. Prove the safety claim by running code. |
| [`architect`](skills/architect/SKILL.md) | Code will cross a function boundary and the types and module shape should be settled first. |
| [`codebase-design`](skills/codebase-design/SKILL.md) | Architect or Arena needs the shared module, interface, seam, depth, and locality vocabulary. |
| [`arena`](skills/arena/SKILL.md) | You want N parallel attempts at the same thing, then to graft the best parts. |
| [`swarm`](skills/swarm/SKILL.md) | You want N parallel workers across different slices or races, then one report. |
| [`interrogate`](skills/interrogate/SKILL.md) | You have a diff, branch, PR, or contested design and want several models to try to break it. |
| [`figure-it-out`](skills/figure-it-out/SKILL.md) | No bundled playbook fits. The skill designs an auditable playbook for the task. |
| [`show-me-your-work`](skills/show-me-your-work/SKILL.md) | You want a reviewable decision trail. |
| [`handoff`](skills/handoff/SKILL.md) | Compact this conversation into a document another agent can pick up. |
| [`reflect`](skills/reflect/SKILL.md) | A long task landed and you want the lesson captured as a skill or check. |
| [`teach`](skills/teach/SKILL.md) | You want to understand a change or subsystem instead of a summary. |
| [`eli5`](skills/eli5/SKILL.md) | You want a simple picture-based explanation. |
| [`wait-what`](skills/wait-what/SKILL.md) | The last message did not land. Re-pitch it. |
| [`tdd`](skills/tdd/SKILL.md) | Build or fix test-first. |
| [`diagnosing-bugs`](skills/diagnosing-bugs/SKILL.md) | Something is broken, throwing, failing, or slow, and you need a diagnosis loop. |
| [`prototype`](skills/prototype/SKILL.md) | Sanity-check a state model or UI with a throwaway sketch. Distinct from the Prototype playbook, which `ayvbrg-mode` selects. |
| [`create-verification-skill`](skills/create-verification-skill/SKILL.md) | The project has no scripted way to drive the real app and record proof. |
| [`maintain-verification-skill`](skills/maintain-verification-skill/SKILL.md) | The verify skill's feature map has drifted from the app. |
| [`playwright-cli`](skills/playwright-cli/SKILL.md) | A browser, Electron, or web UI must be driven and verified. |
| [`unslop`](skills/unslop/SKILL.md) | Clean AI tells out of writing. Automatic in ayvbrg-mode. |
| [`technical-writing`](skills/technical-writing/SKILL.md) | Docs, RFCs, readmes, PR descriptions, or commit messages. |
| [`writing-for-agents`](skills/writing-for-agents/SKILL.md) | A skill, `AGENTS.md`, or agent-facing reference is changing. |
| [`deslop`](skills/deslop/SKILL.md) | Strip machine-written code patterns before commit or review. |
| [`no-comments`](skills/no-comments/SKILL.md) | Strip narrating comments before review. Spawns Comment Sicko. |
| [`make-pr-easy-to-review`](skills/make-pr-easy-to-review/SKILL.md) | Prepare a pull request for review without changing behavior. |
| [`commit-push`](skills/commit-push/SKILL.md) | Commit, or publish a branch and its pull request. |
| [`resolving-merge-conflicts`](skills/resolving-merge-conflicts/SKILL.md) | An in-progress git merge or rebase has conflicts. |
| [`to-spec`](skills/to-spec/SKILL.md) | Turn an established conversation into a tracker-backed spec. |
| [`to-tickets`](skills/to-tickets/SKILL.md) | Split an approved spec into vertical-slice tickets with explicit blockers. |
| [`init-ayvbrg-skills`](skills/init-ayvbrg-skills/SKILL.md) | A repository's agent context map is missing or stale. |
| [`wayfinder`](skills/wayfinder/SKILL.md) | Plan work larger than one session as decision tickets on the issue tracker. |
| [`wizard`](skills/wizard/SKILL.md) | Generate a bash wizard for steps only a human can perform. |
| [`grill-me`](skills/grill-me/SKILL.md) | Stress-test a plan or design with a relentless interview. |
| [`grill-with-docs`](skills/grill-with-docs/SKILL.md) | The same interview, and write ADRs and a glossary as you go. |
| [`grilling`](skills/grilling/SKILL.md) | Trigger phrases that start a grill interview. |
| [`domain-modeling`](skills/domain-modeling/SKILL.md) | Sharpen terminology, a `CONTEXT.md`, or an ADR. |
| [`improve-codebase-architecture`](skills/improve-codebase-architecture/SKILL.md) | Scan for deepening opportunities and grill through one. |
| [`frontend-design`](skills/frontend-design/SKILL.md) | Design a visual interface that should not read as a template. |
| [`automate-me`](skills/automate-me/SKILL.md) | Draft or revise a personal `-mode` skill from how you actually work. |
| [`research`](skills/research/SKILL.md) | Outside-repo questions. File durable findings in the shared vault. |
| [`exa-web-search`](skills/exa-web-search/SKILL.md) | Search current web sources through Exa. |
| [`context7-docs`](skills/context7-docs/SKILL.md) | Retrieve current library or API docs from Context7. |
| [`access-production-data`](skills/access-production-data/SKILL.md) | Query production data and telemetry under the repo's access rules. |
| [`genmedia`](skills/genmedia/SKILL.md) | Operate fal.ai image, video, and audio endpoints. |
| [`gemini-api-dev`](skills/gemini-api-dev/SKILL.md) | Build against Gemini API hosted models and current SDKs. |
| [`delegate`](skills/delegate/SKILL.md) | Hand one bounded coding task to a named model. Native subagent when the harness serves the model, its CLI otherwise. |

</details>

One request can load several companion skills and still keep one primary
playbook. A cross-module feature selects Feature, then loads `how`,
`architect`, `arena`, Type System Discipline, and Prove It Works as their
conditions arise.

## Principles

There are fifteen principle skills.
[`ayvbrg-mode`](skills/ayvbrg-mode/SKILL.md) indexes them inline and reads that
index at task start. Other skills reference a principle by name. The index
points at the full rule.

Read a leaf before you apply it. Name the principle that shaped a decision and
the choice it changed. A citation with no decision behind it means the leaf
was skipped.

<details>
<summary>All fifteen principles</summary>

| Principle | Group | Rule |
| --- | --- | --- |
| [Foundational Thinking](skills/principle-foundational-thinking/SKILL.md) | Core | Get the data structures right so later code is obvious. |
| [Laziness Protocol](skills/principle-laziness-protocol/SKILL.md) | Core | Bias toward deletion and the smallest change that solves the problem. |
| [Minimize Reader Load](skills/principle-minimize-reader-load/SKILL.md) | Core | Count layers between question and answer. Collapse one-caller wrappers. Shrink hidden state. |
| [Redesign from First Principles](skills/principle-redesign-from-first-principles/SKILL.md) | Core | Redesign as if the new requirement had been there from day one. |
| [Experience First](skills/principle-experience-first/SKILL.md) | Core | Choose the interaction the user will understand over implementation convenience. |
| [Exhaust the Design Space](skills/principle-exhaust-the-design-space/SKILL.md) | Core | Try several credible designs before committing when there is no local precedent. |
| [Type System Discipline](skills/principle-type-system-discipline/SKILL.md) | Architecture | Make illegal states unrepresentable. Name the data shape first. |
| [Boundary Discipline](skills/principle-boundary-discipline/SKILL.md) | Architecture | Validate at CLI, config, network, and API boundaries. Keep domain logic typed and pure. |
| [Make Operations Idempotent](skills/principle-make-operations-idempotent/SKILL.md) | Architecture | Converge to the same end state after retries and partial runs. |
| [Separate Before Serializing Shared State](skills/principle-separate-before-serializing-shared-state/SKILL.md) | Architecture | Give concurrent writers separate files or branches before taking a lock. |
| [Prove It Works](skills/principle-prove-it-works/SKILL.md) | Verification | Check the real artifact. A compile, a delegate summary, or "it looks right" is not proof. |
| [Fix Root Causes](skills/principle-fix-root-causes/SKILL.md) | Verification | Trace each symptom to the mechanism. Do not patch the crash with a nil check. |
| [Guard the Context Window](skills/principle-guard-the-context-window/SKILL.md) | Delegation | Route bulk to subagents. Keep summaries in the main thread. |
| [Never Block on the Human](skills/principle-never-block-on-the-human/SKILL.md) | Delegation | Decide reversible work. Pause only for force-push, deploys, data deletion, or customer messages. |
| [Encode Lessons in Structure](skills/principle-encode-lessons-in-structure/SKILL.md) | Meta | Encode a repeated instruction as a lint, type, check, or script instead of more text. |

</details>

## Model routing

Do not put a model id in a prompt or a skill. Name a role.
[`skills/ayvbrg-mode/references/delegates.md`](skills/ayvbrg-mode/references/delegates.md)
is the only source for model, default parameters, and CLI runner. Skills and
playbooks say `Use the Heavy reasoning role in
../ayvbrg-mode/references/delegates.md`. Every role dispatches through the
[`delegate`](skills/delegate/SKILL.md) skill. It spawns a subagent in the
current harness when that harness serves the model. Codex serves `gpt-5.6-sol`
and the codex-router models. Claude Code serves `claude-fable-5-1` and `opus`. A model the
harness cannot serve runs through its CLI runner.

If you name a model, it replaces that row's default for the run. If a runner is
missing, the remaining rows run. One completed row is allowed. State that the
result has no cross-model corroboration.

| Role | Model | Parameters | CLI runner | Use |
| --- | --- | --- | --- | --- |
| Heavy reasoning | `gpt-5.6-sol` | effort `high` | Codex | Implementation, synthesis, and difficult judgment. |
| Cheap explorer | `opencode-go/glm-5.3-flash` | effort `high` | Codex | Source research, broad searches, and parallel coverage. |
| Fast miner | `opencode-go-responses/muse-spark-1.3-contributor` | effort `high` | Codex | Transcript mining, log sweeps, and one-pass summaries of many files. |
| Prose and judgment | `claude-fable-5-1` | no effort override | Claude Code | Review and writing. |
| Diversity panel | `gpt-5.6-sol`, `grok-4.6`, `claude-fable-5-1` | see `delegates.md` | Codex, Cursor SDK, Claude Code | Competing implementations or judges. Start every available row together. |
| Reviewers | `gpt-5.6-sol`, `opus` | see `delegates.md` | Codex, Claude Code | Code review fan-out for `interrogate` and work-until-done. Same prompt on every row. |

Every brief names the goal, owned files, constraints, completion criteria, and
exact verification commands. Pass file paths. Do not paste file contents into
the brief. The parent reviews the diff and the runtime evidence.

There is no slash command for a role. The playbook or skill dispatches it.
Type the prompt in the table. After the agent reads `delegates.md`, it must
dispatch the role in that row.

| When | Role | Prompt |
| --- | --- | --- |
| Feature or refactor implementation | Heavy reasoning | `/ayvbrg-mode add resumable uploads. a cancelled upload should resume from its last confirmed chunk after restart.` |
| How, why, or a broad search | Cheap explorer, then Heavy reasoning | `/how do we cancel runs? do we have an n+1 when we look up every run to cancel?` |
| Design that crosses a module boundary | Diversity panel | `design this instrumentation to be high signal with no false positives. /architect this first.` |
| Competing implementations | Diversity panel | `/arena take my prompt to the arena verbatim. i want to compare their proposals with yours.` |
| Coverage across many packages | Cheap explorer | `/swarm check every package under packages/ against its check.sh. one worker per package. one report.` |
| Review a diff, branch, or PR | Reviewers | `/interrogate review this pr.` |
| Override one reviewer model | Reviewers, named model replaces that row | `/interrogate review this pr with opus.` |
| Prose pass on a reply or doc | Prose and judgment | `can we unslop and tighten the new changes?` |

## Playbook layers

| Layer | Selected by | Responsibility |
| --- | --- | --- |
| Global instructions | Harness startup | Always-on behavior, rule map, and safety constraints |
| `ayvbrg-mode` | Explicit user invocation | Chooses one primary playbook |
| Primary playbook | Mode, from task intent | Owns the workflow and completion criteria |
| Companion skill | Mode or playbook trigger | Adds a focused method without replacing the playbook |
| Principle skill | Its condition in the mode or playbook | Applies one design or verification constraint |
| Delegate role | The owning skill, through `references/delegates.md` | Chooses a runner and model without changing workflow ownership |

## Sources

- [Oh My Pi](https://github.com/can1357/oh-my-pi) defines the native and shared
  context providers, their precedence, and the `/skill:<name>` command.
- OpenAI [Codex skills](https://developers.openai.com/codex/skills) documents
  `$<skill-name>` mentions and the `/skills` selector.
- [Cursor pstack](https://github.com/cursor/plugins/tree/main/pstack) is the
  upstream for `ayvbrg-mode`, its playbooks, and the principle set. This
  repository adds cross-harness role metadata, one `delegates.md` registry, and
  local workflow skills.
- [Matt Pocock's skills](https://github.com/mattpocock/skills) provide several
  workflow skills. Local copies keep the shared-vault research contract,
  tracker setup, and explicit invocation policy.
- OpenAI [Harness engineering](https://openai.com/index/harness-engineering/)
  is the source for the short instruction map, progressive disclosure, and
  mechanically enforced invariants.
- Anthropic [The new rules of context engineering for Claude 5 generation
  models](https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models)
  is the source for cutting duplicate constraints that frontier models already
  handle.
