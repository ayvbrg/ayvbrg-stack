# Pstack for Codex and Claude Code

This catalog ports [upstream pstack](https://github.com/cursor/plugins/tree/53e579f1481697931fc44f5445171397cfa2b24b/pstack) to Codex and Claude Code. Either main agent can call the other CLI through [Delegate](skills/delegate/SKILL.md). `ayvbrg-mode` is the local name for `poteto-mode`. Core skill behavior follows the pinned upstream source. CLI adaptations live directly in the affected skills; Delegate owns model selection and subagent transport.

## Start a task

Invoke `$ayvbrg-mode` in Codex or `/ayvbrg-mode` in Claude Code when you want its workflows. Use the same syntax for another skill's name.

```text
$ayvbrg-mode Add resumable uploads. Verify recovery after an app restart
and open a PR with the evidence. Leave it open for review.
```

Use `$how` for a traced explanation, `$why` for rationale, `$architect` for design, and `$interrogate` for a review in the parent, or request adversarial mode for two independent reviewers. `$teach` explains the current subject in plain language; `$bro` restates the last response simply. Interrogate uses the local review modes described above. Ask `$ayvbrg-help` which skill or playbook fits a task, or how to repair a run that went wrong.

The mode selects investigation, feature, bug-fix, refactoring, performance, prototype, multi-phase planning, verification, and delivery playbooks. Read the selected playbook for its complete steps. State any narrower stopping point in the request.

Use `implement-spec` with an existing spec and its tickets to run the [Implement spec playbook](skills/ayvbrg-mode/playbooks/implement-spec.md). It runs concurrent implementers and merger workers, completes two adversarial reviews and fixes, cleans up worker worktrees, then opens one ready PR and stops. Local planning skills own spec and ticket authoring.

[Plan startup](skills/ayvbrg-mode/references/plan-startup.md) reuses an unresolved plan or runs Plan add for new implementation work, then continues through Autopilot. The user's current chat is the main thread; workers are its spawned delegates. A new session can resume the plan without an outgoing coordinator handoff. Existing session records remain history and running delegates retain their file grants. Read-only tasks and explicit plan-skill requests keep their narrower scope.

Ask ayvbrg-mode to plan a multi-phase change to create one `.plans/<state>/<slug-id>/` folder with `plan.md`, `spec.md`, and tickets. The [Multi-phase plan playbook](skills/ayvbrg-mode/playbooks/multi-phase-plan.md) uses `ayvbrg-agent` for bounded read-only exploration and stops before coding. Later, `dispatch plan <plan-id>` in the mode runs the ready PR phases through [Autopilot](skills/ayvbrg-mode/playbooks/autopilot.md).

Use [Automate me](skills/automate-me/SKILL.md) to create or revise a repeatable workflow as a workspace playbook. It loads OpenAI Docs for GPT-6 and Writing for agents before drafting and adds the workflow to the playbook index.

## Configure a workspace

Run `$setup-ayvbrg-skills` once per workspace. It inspects existing configuration, asks one topic at a time about local plans, domain docs, and worktree storage and naming, then saves the answers under `docs/agents/`. Reruns preserve saved answers and ask only for missing choices. You can also request a change to just the worktree preferences.

[Worktree preferences](rules/worktrees.md) defines how workflows read `docs/agents/worktrees.md`. Delegates use the canonical workspace's configuration. Existing worktrees stay in place, and cleanup discovers them through Git even when they live outside the configured root.

## Configure models

Edit [the delegation table](skills/ayvbrg-mode/references/delegates.md) directly. It records your model choices with explicit model IDs, effort, thinking, fast settings, and the `codex` or `claude-code` runner.

The table stores your model selections. [Delegate](skills/delegate/SKILL.md) translates those selections to the current runner's model and reasoning parameters and checks availability. Defaults do not establish account access. The Claude Code agent definitions and Codex Ayvbrg Agent supply instructions without model pins; the caller selects model and effort through Delegate. Codex CI Watcher and Comment Sicko pin their Luna settings in their agent files; keep those definitions aligned with the table. A session-only model override does not change saved settings.

## GPT-6 instruction migration

The October 2026 instruction update follows OpenAI's [GPT-6 migration guidance](https://developers.openai.com/api/docs/guides/latest-model) and [skills audit guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra). The saved OpenAI roles already use GPT-6 models. The update keeps their workload tiers and effort settings, along with the Claude roles used for independent perspectives.

[Never Block on the Human](skills/principle-never-block-on-the-human/SKILL.md) owns completion and authorization. [Prove It Works](skills/principle-prove-it-works/SKILL.md) owns verification scope and stopping criteria. Workflow callers use these rules so a routine edit can finish with focused evidence, while architectural choices still receive design exploration. User-requested checkpoints, planning-only outputs, and publication boundaries remain explicit.

## Scope

Local plan skills own spec authoring, ticket breakdowns, and plan records. Ayvbrg mode can write a multi-phase plan and dispatch its PR phases. For full autopilot, [Autopilot-full](skills/ayvbrg-mode/playbooks/autopilot-full.md) assigns one owner per PR through merge, with independent verification and hourly audits. See [Claude Code, Codex, and T3 tools](skills/ayvbrg-mode/references/autopilot-runtime.md) for runtime commands. Cursor's hosted bot UI remains outside this workflow.

The local planning skills and selected Matt engineering skills are installed alongside the pstack port. The remaining local utilities are listed separately in [the reference](REFERENCE.md).

## Install and verify

Run `./link-agent-skills.sh` from the checkout intended to provide your active configuration, then `./link-agent-skills.sh check`. See [installation details](REFERENCE.md#installation-and-updates). Publishing a PR does not activate that checkout.

The installer configures Codex and Claude Code. Both load the shared skills, rules, and global instructions. [Delegate](skills/delegate/SKILL.md#choose-the-runner) uses Herdr panes inside Herdr, native subagents for the same harness when available, and CLI tasks otherwise. Delegates default to `ayvbrg-agent` unless the orchestrator selects another definition. Claude Code CLI loads it with `--agent`; Codex CLI receives its instructions in the brief.

Behavioral rules remain Markdown instructions linked from `AGENTS.md` and the relevant skills. [Native Codex rules](https://learn.chatgpt.com/docs/agent-configuration/rules) govern command execution permissions; they do not replace these workflow instructions.

## Selective upstream updates

The original baseline remains `53e579f1481697931fc44f5445171397cfa2b24b`. Selected workflow changes were imported from [pstack at 4e5b1cf2ccb0](https://github.com/cursor/plugins/tree/4e5b1cf2ccb0ea3716f08c8ee0a5856b5ab93536/pstack): stack and Orchestrate, Swarm evidence, Babysit ownership, Shipping lane reuse, append-only decision trails, Architect red flags, measurement checks, and Reflect findings without quotas. The [upstream comparison](https://github.com/cursor/plugins/compare/53e579f1481697931fc44f5445171397cfa2b24b...4e5b1cf2ccb0ea3716f08c8ee0a5856b5ab93536) records the source changes. This is a selective import, not a claim that the entire catalog matches that revision.

The [Autopilot playbook](skills/ayvbrg-mode/playbooks/autopilot.md) replaces the plan-dispatch skill and retains `.plans` execution. Ayvbrg-mode routes each workflow directly to its playbook; they share [plan execution](skills/ayvbrg-mode/references/execute-plan.md). Plain mode delivers verified ready PRs; [stack](skills/ayvbrg-mode/playbooks/autopilot-stack.md) delivers a verified chain for the user to land; [full](skills/ayvbrg-mode/playbooks/autopilot-full.md) permits owner merges under the user's grant. [Orchestrate](skills/ayvbrg-mode/playbooks/orchestrate.md) scales verification to each program unit. Orchestrate also invalidates dependent receipts when a prerequisite changes. All preserve local records, saved models, and Delegate's Codex/Claude/T3 transport choices. PR-opening Interrogate explicitly uses the existing two-reviewer adversarial mode; Swarm remains separate.

[Benchmark checklist](skills/benchmark-checklist/SKILL.md) and [Explain the Number](skills/principle-explain-the-number/SKILL.md) vet measured performance and eval claims. Cursor-hosted bot routines remain excluded.
