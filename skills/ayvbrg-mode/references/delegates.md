# Delegate roles

Choose the row for the job being dispatched. Each row is independently configurable even when several jobs start with the same model. Caller-supplied specifications override that job's default. A role name selects settings; it does not create a delegation trigger.

[Delegate](../../delegate/SKILL.md) owns runners, effort validation, fallback, briefs, file ownership, acceptance, and lifecycle cleanup. Honor explicit effort in this registry. Validate exact IDs and parameters against the current runner before dispatch. For a job absent from this registry, record a task-specific model and effort instead of assigning an unrelated role.

A candidate panel dispatches every row. A judge or decision-trail pool selects one row. Reviewer panels require both independent assessments. The calling workflow owns when each applies and its completion criteria.

Use [Delegate's fallback policy](../../delegate/SKILL.md#choose-the-runner) for unavailable or failed assignments. Preserve required counts and report actual models, effort, substitutions, and reduced family diversity.

## Implementation

| Role                    | Model         | Parameters                  | Runner        |
| ----------------------- | ------------- | --------------------------- | ------------- |
| Feature implementer     | `gpt-5.6-sol` | effort `medium`             | Codex         |
| Refactoring implementer | `grok-4.6`    | effort `xhigh`, fast `true` | Cursor SDK    |
| Bug-fix implementer     | `grok-4.6`    | effort `xhigh`, fast `true` | Cursor SDK    |
| Performance implementer | `gpt-5.6-sol` | effort `high`               | Codex         |
| Hillclimb implementer   | `gpt-5.6-sol` | effort `high`               | Codex         |
| Plan dispatcher         | `gpt-6-astra` | effort `low`                | Codex session |
| Plan implementer        | `gpt-5.6-sol` | effort `medium`             | Codex         |
| Plan fixer              | `gpt-5.6-sol` | effort `medium`             | Codex         |
| Figure-it-out worker    | `gpt-5.6-sol` | effort `medium`             | Codex         |

Plan dispatcher starts a separate worker session through [Plan-dispatch](../../plan-dispatch/references/launch.md). Its bounded delegates use the remaining rows. A Figure-it-out unit may supply the matching specialized implementation role.

## Exploration

| Role                       | Model                             | Parameters                 | Runner     |
| -------------------------- | --------------------------------- | -------------------------- | ---------- |
| How explorer               | `opencode-go/deepseek-v4.1-flash` | effort `high`              | Codex      |
| How explainer              | `gpt-5.6-sol`                     | effort `medium`            | Codex      |
| Why investigator           | `gpt-5.6-sol`                     | effort `medium`            | Codex      |
| Why category investigator  | `grok-4.6`                        | effort `high`, fast `true` | Cursor SDK |
| Why synthesizer            | `gpt-5.6-sol`                     | effort `medium`            | Codex      |
| Swarm worker               | `opencode-go/deepseek-v4.1-flash` | effort `high`              | Codex      |
| Architecture explorer      | `opencode-go/deepseek-v4.1-flash` | effort `high`              | Codex      |
| Research investigator      | `opencode-go/deepseek-v4.1-flash` | effort `high`              | Codex      |
| Verification source reader | `opencode-go/deepseek-v4.1-flash` | effort `high`              | Codex      |
| Plan explorer              | `opencode-go/deepseek-v4.1-flash` | effort `high`              | Codex      |
| Automation history miner   | `opencode-go/deepseek-v4.1-flash` | effort `high`              | Codex      |
| Recall history miner       | `opencode-go/deepseek-v4.1-flash` | effort `high`              | Codex      |

Why investigator handles the default source set. Why category investigator handles one category in the explicit full-source panel. History miners receive only sources permitted by the applicable history rule.

## Reflection and assessment

| Role                         | Model              | Parameters      | Runner           |
| ---------------------------- | ------------------ | --------------- | ---------------- |
| Reflect judgment reviewer    | `claude-fable-5-1` | effort `high`   | Claude Agent SDK |
| Reflect tooling reviewer     | `gpt-5.6-sol`      | effort `medium` | Codex            |
| Reflect synthesizer          | `gpt-5.6-sol`      | effort `medium` | Codex            |
| Figure-it-out judge          | `gpt-5.6-sol`      | effort `medium` | Codex            |
| Plan simplification reviewer | `claude-fable-5-1` | effort `medium` | Claude Agent SDK |

Figure-it-out worker, Figure-it-out judge, and Plan simplification reviewer establish defaults for jobs whose model selection was previously unspecified. Existing workflow counts and sequences stay unchanged.

## Arena candidates

| Role              | Model              | Parameters                  | Runner           |
| ----------------- | ------------------ | --------------------------- | ---------------- |
| Arena candidate A | `gpt-5.6-sol`      | effort `medium`             | Codex            |
| Arena candidate B | `grok-4.6`         | effort `xhigh`, fast `true` | Cursor SDK       |
| Arena candidate C | `claude-fable-5-1` | effort `medium`             | Claude Agent SDK |

## Architect candidates

| Role                  | Model              | Parameters                  | Runner           |
| --------------------- | ------------------ | --------------------------- | ---------------- |
| Architect candidate A | `gpt-5.6-sol`      | effort `medium`             | Codex            |
| Architect candidate B | `grok-4.6`         | effort `xhigh`, fast `true` | Cursor SDK       |
| Architect candidate C | `claude-fable-5-1` | effort `medium`             | Claude Agent SDK |

## Arena judge pool

| Role          | Model              | Parameters                  | Runner           |
| ------------- | ------------------ | --------------------------- | ---------------- |
| Arena judge A | `gpt-5.6-sol`      | effort `high`               | Codex            |
| Arena judge B | `grok-4.6`         | effort `xhigh`, fast `true` | Cursor SDK       |
| Arena judge C | `claude-fable-5-1` | effort `medium`             | Claude Agent SDK |

## Decision trail reviewers

| Role                      | Model              | Parameters                  | Runner           |
| ------------------------- | ------------------ | --------------------------- | ---------------- |
| Decision trail reviewer A | `gpt-5.6-sol`      | effort `medium`             | Codex            |
| Decision trail reviewer B | `grok-4.6`         | effort `xhigh`, fast `true` | Cursor SDK       |
| Decision trail reviewer C | `claude-fable-5-1` | effort `medium`             | Claude Agent SDK |

## Interrogate reviewers

| Role                   | Model              | Parameters         | Runner           |
| ---------------------- | ------------------ | ------------------ | ---------------- |
| Interrogate reviewer A | `gpt-5.6-sol`      | effort `medium`    | Codex            |
| Interrogate reviewer C | `claude-fable-5-1` | no effort override | Claude Agent SDK |

## Plan reviewers

| Role            | Model              | Parameters         | Runner           |
| --------------- | ------------------ | ------------------ | ---------------- |
| Plan reviewer A | `gpt-5.6-sol`      | effort `medium`    | Codex            |
| Plan reviewer C | `claude-fable-5-1` | no effort override | Claude Agent SDK |

## Agent configuration reviewers

| Role                           | Model              | Parameters         | Runner           |
| ------------------------------ | ------------------ | ------------------ | ---------------- |
| Agent configuration reviewer A | `gpt-5.6-sol`      | effort `medium`    | Codex            |
| Agent configuration reviewer C | `claude-fable-5-1` | no effort override | Claude Agent SDK |

CI-watcher and Comment Sicko retain the fixed settings in their named agent definitions. Their workflows select them directly.
