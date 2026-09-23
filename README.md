# Pstack for Codex and Claude Code

This catalog ports [upstream pstack](https://github.com/cursor/plugins/tree/53e579f1481697931fc44f5445171397cfa2b24b/pstack) to Codex and Claude Code. Either main agent can call the other CLI through [Delegate](skills/delegate/SKILL.md). `ayvbrg-mode` is the local name for `poteto-mode`. Core skill behavior follows the pinned upstream source. CLI adaptations live directly in the affected skills; Delegate owns model selection and subagent transport.

## Start a task

Invoke `$ayvbrg-mode` in Codex or `/ayvbrg-mode` in Claude Code when you want its workflows. Use the same syntax for another skill's name.

```text
$ayvbrg-mode Add resumable uploads. Verify recovery after an app restart
and open a PR with the evidence. Leave it open for review.
```

Use `$how` for a traced explanation, `$why` for rationale, `$architect` for design, and `$interrogate` for a review in the parent, or request adversarial mode for two independent reviewers. `$teach` explains the current subject in plain language; `$bro` restates the last response simply. Interrogate uses the local review modes described above.

The mode selects investigation, feature, bug-fix, refactoring, performance, prototype, multi-phase planning, verification, and delivery playbooks. Read the selected playbook for its complete steps. State any narrower stopping point in the request.

Use `implement-spec` with an existing spec and its tickets to run the [Implement spec playbook](skills/ayvbrg-mode/playbooks/implement-spec.md). It runs concurrent implementers and merger workers, completes two adversarial reviews and fixes, cleans up worker worktrees, then opens one ready PR and stops. Local planning skills own spec and ticket authoring.

Ask ayvbrg-mode to plan a multi-phase change to create one `.plans/<state>/<slug-id>/` folder with `plan.md`, `spec.md`, and tickets. The [Multi-phase plan playbook](skills/ayvbrg-mode/playbooks/multi-phase-plan.md) uses `ayvbrg-agent` for bounded read-only exploration and stops before coding. Later, `dispatch plan <plan-id>` in the mode runs the ready PR phases through [Plan dispatch](skills/ayvbrg-mode/playbooks/plan-dispatch.md).

## Configure models

Edit [the delegation table](skills/ayvbrg-mode/references/delegates.md) directly. It records your model choices with explicit model IDs, effort, thinking, fast settings, and the `codex`, `claude-code`, or `cursor` runner.

The table stores your model selections. [Delegate](skills/delegate/SKILL.md) translates those selections to the current runner's model and reasoning parameters and checks availability. Defaults do not establish account access. The Claude Code agent definitions and Codex Ayvbrg Agent supply instructions without model pins; the caller selects model and effort through Delegate. Codex CI Watcher and Comment Sicko pin their Luna settings in their agent files; keep those definitions aligned with the table. A session-only model override does not change saved settings.

## Scope

Local plan skills own spec authoring, ticket breakdowns, and coordinator notes. Ayvbrg mode can write a multi-phase plan and dispatch its PR phases. Standing autopilot, Cursor's hosted bot UI, and automatic merging remain outside this workflow.

The local planning skills and selected Matt engineering skills are installed alongside the pstack port. The remaining local utilities are listed separately in [the reference](REFERENCE.md).

## Install and verify

Run `./link-agent-skills.sh` from the checkout intended to provide your active configuration, then `./link-agent-skills.sh check`. See [installation details](REFERENCE.md#installation-and-updates). Publishing a PR does not activate that checkout.

The installer configures Codex and Claude Code. Both load the shared skills, rules, and global instructions. A Claude Code delegate runs through `claude -p --agent <role>` with the selected model and effort; `ayvbrg-agent`, `ci-watcher`, and `comment-sicko` are installed roles. A Codex delegate runs natively when available or through `codex exec`. Cursor remains an external runner without catalog installation.

Behavioral rules remain Markdown instructions linked from `AGENTS.md` and the relevant skills. [Native Codex rules](https://learn.chatgpt.com/docs/agent-configuration/rules) govern command execution permissions; they do not replace these workflow instructions.
