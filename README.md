# Agents

One source tree supplies global instructions, skills, shared contracts, and the shared subagents to Claude Code, Codex, Cursor, and OpenCode. Home Manager snapshots this configuration into the Nix store and links each runtime to the active snapshot. Repository instructions still take precedence for local commands, checks, and conventions.

This is a personal agent setup. Read [`AGENTS.md`](AGENTS.md), the bootstrap script, and every skill you plan to keep before installing it. Remove rules that do not fit your repositories. Blindly adopting another person's agent policy is a good way to grant the wrong tool too much authority.

## What gets installed

[`home/dotfiles.nix`](../../home/dotfiles.nix) owns the links. Edits stay inactive in `$HOME/dotfiles` until `./bootstrap.sh --apply` rebuilds the machine and activates a new Nix store snapshot.

| Source | Installed path | Read by |
| --- | --- | --- |
| [`AGENTS.md`](AGENTS.md) | `~/.agents/AGENTS.md` | Canonical path for people and shared skills |
| [`AGENTS.md`](AGENTS.md) | `~/.claude/CLAUDE.md` | Claude Code |
| [`AGENTS.md`](AGENTS.md) | `~/.codex/AGENTS.md` | Codex |
| [`AGENTS.md`](AGENTS.md) | `~/.cursor/rules/agents.mdc` | Cursor workspaces under `$HOME` |
| [`AGENTS.md`](AGENTS.md) | `~/.config/opencode/AGENTS.md` | OpenCode |
| [`skills/`](skills/) | `~/.agents/skills` and `~/.claude/skills` | Shared skill discovery |

Each runtime also gets its own `ayvbrg-agent`, `ci-watcher`, and `comment-sicko` definitions. Those formats differ, so they live under [`agents/`](agents/) instead of sharing one file.

## Install on a new Mac

The supported installer configures the whole Apple Silicon Mac. To reuse only this agent setup, follow [Reuse only the agent setup](#reuse-only-the-agent-setup).

Run the root installer. It checks Xcode Command Line Tools, clones the repository,
preserves conflicting managed files, and applies the Mac configuration.

```bash
curl --proto '=https' --tlsv1.2 -fsSL \
  https://raw.githubusercontent.com/ayvbrg/dotfiles/main/bootstrap.sh | bash
```

If macOS opens the Command Line Tools installer, finish it and run the same
command again. The bootstrap pauses when the age identity is missing. Restore it
with [`secrets/README.md`](../../secrets/README.md), sign in to the Mac App Store,
and rerun `./bootstrap.sh` from `$HOME/dotfiles`.

Installation is complete when `./bootstrap.sh --check` exits successfully. The
bootstrap also prints the macOS permissions, application sign-ins, and
first-launch work that remain.

### Reuse only the agent setup

Use the table above as the contract when another dotfiles manager owns your machine. Copy `config/agents/`, reproduce the links for the runtimes you use, and remove the rest. Keep one physical `AGENTS.md`; several independent copies will drift.

Do not run this repository's full bootstrap merely to install the agent files. The bootstrap also owns packages, macOS defaults, Homebrew applications, services, secrets, editors, and shell configuration.

## Verify the live links

Run this after installation or after changing the link declarations:

```bash
for target in \
  "$HOME/.agents/AGENTS.md" \
  "$HOME/.agents/skills" \
  "$HOME/.claude/CLAUDE.md" \
  "$HOME/.claude/skills" \
  "$HOME/.codex/AGENTS.md" \
  "$HOME/.cursor/rules/agents.mdc" \
  "$HOME/.config/opencode/AGENTS.md"; do
  printf '%s -> %s\n' "$target" "$(realpath "$target")"
done
```

Every resolved path should start with `/nix/store`. A missing path or a path into `$HOME/dotfiles` means Home Manager has not activated the current snapshot.

The runtimes refresh at different times:

| Runtime | Global entry point | Refresh after an edit |
| --- | --- | --- |
| Claude Code | `~/.claude/CLAUDE.md` | Start a new session |
| Codex | `~/.codex/AGENTS.md` | Start a new run or terminal UI session |
| OpenCode | `~/.config/opencode/AGENTS.md` | It reads instructions while assembling requests |
| Cursor | `~/.cursor/rules/agents.mdc` | Start a new session in a workspace under `$HOME` |

Starting a new session is the safe cross-runtime habit. Project-level instruction files continue to layer on top of the global file.

## Use the workflows

Invoke [`/ayvbrg-mode`](skills/ayvbrg-mode/SKILL.md) at the start of a task that needs a rigorous plan and proof. It reads the request, copies one playbook's steps into the task list, and activates supporting skills when their triggers fire.

Name a user-invoked skill explicitly. In a client with slash commands, type `/ayvbrg-mode`. In the Codex app, select the skill or type `$ayvbrg-mode`. Model-invoked skills have discoverable trigger descriptions and may activate when the request matches them. [`/work-until-done`](skills/work-until-done/SKILL.md) is user-invoked, so another workflow will not start it on your behalf.

```
/ayvbrg-mode this PR has a subtle bug where the scroll drifts every 750ms even when idle. Repro
first, then fix and verify.
```

```
/ayvbrg-mode build a small feature behind a feature flag. Verify it really works.
```

When invoked it:

1. Opens a todo list. The first item is reading the inline principles index in the skill.
2. Matches the task to a [playbook](skills/ayvbrg-mode/playbooks/) and copies the steps in verbatim.
3. Routes to the other skills as the steps fire.
4. Writes unslopped replies framed for the consumer and the maintainer.

The full rules live in [`skills/ayvbrg-mode/SKILL.md`](skills/ayvbrg-mode/SKILL.md).

<details>
<summary>The twenty playbooks</summary>

| Playbook | For |
| --- | --- |
| [Investigation](skills/ayvbrg-mode/playbooks/investigation.md) | A read-only question about the code in front of you. |
| [Research run](skills/ayvbrg-mode/playbooks/research-run.md) | A fact from outside this repo, captured as a vault page. |
| [Learn](skills/ayvbrg-mode/playbooks/learn.md) | You want to understand something yourself. |
| [Bug fix](skills/ayvbrg-mode/playbooks/bug-fix.md) | Reproduce a defect, root-cause it, and fix with runtime evidence. |
| [Feature](skills/ayvbrg-mode/playbooks/feature.md) | New or changed behavior, built from a named data shape. |
| [Refactor](skills/ayvbrg-mode/playbooks/refactor.md) | A behavior-preserving change to structure inside one area. |
| [Sweep](skills/ayvbrg-mode/playbooks/sweep.md) | The same mechanical edit at many sites. |
| [Prototype](skills/ayvbrg-mode/playbooks/prototype.md) | A throwaway sketch that answers a design question by observation. |
| [UI change](skills/ayvbrg-mode/playbooks/ui-change.md) | Anything a person looks at. The gate is the rendered result. |
| [Authoring a skill](skills/ayvbrg-mode/playbooks/authoring-a-skill.md) | Writing or editing a SKILL.md, an AGENTS.md, or anything else an agent consumes. |
| [Dotfiles change](skills/ayvbrg-mode/playbooks/dotfiles-change.md) | Nix, Homebrew, symlinks, secrets, shell, or editor config. |
| [Chart a big effort](skills/ayvbrg-mode/playbooks/chart-a-big-effort.md) | A big feature mapped as decision tickets. Charts and stops. |
| [Autonomous run](skills/ayvbrg-mode/playbooks/autonomous-run.md) | One long task driven to a checkable predicate without stopping. |
| [Delegate](skills/ayvbrg-mode/playbooks/delegate.md) | One bounded task handed to a coding agent outside this session. |
| [Babysit](skills/ayvbrg-mode/playbooks/babysit.md) | One pull request driven to merge-ready. |
| [Opening a PR](skills/ayvbrg-mode/playbooks/opening-a-pr.md) | Invoked at the end of every building playbook. |
| [Hand off](skills/ayvbrg-mode/playbooks/hand-off.md) | You are stopping and someone else continues. |
| [Pick up](skills/ayvbrg-mode/playbooks/pick-up.md) | You are continuing someone else's in-flight work. |
| [Production data](skills/ayvbrg-mode/playbooks/production-data.md) | A question or change against a live database, telemetry store, or flag. |
| [Workspace cleanup](skills/ayvbrg-mode/playbooks/workspace-cleanup.md) | Reclaiming worktrees, session branches, and `.workspaces`. |

</details>

A large effort with no matching playbook routes to [`/figure-it-out`](skills/figure-it-out/SKILL.md). Work still wrapped in fog about its destination routes to [`/wayfinder`](skills/wayfinder/SKILL.md), which charts it as a map of decision tickets.

## Work until done

[`/work-until-done`](skills/work-until-done/SKILL.md) takes a spec and its tickets and works the task graph to a ready pull request per affected repo. Publication ends the session. The pull request goes to you.

This is the skill for going to bed or saying "trust it when I'm back". Type it yourself; the router does not route to it.

```
/work-until-done
/work-until-done #123 #124
/work-until-done docs/specs/billing.md
/work-until-done #123, implement with codex
```

Tickets are a task graph. Each frontier ticket gets its own worktree and implementer; a merger folds it into the draft PR branch and runs the repo's checks. When every ticket is merged, one review pass runs two adversarial reviewers plus an over-engineering reviewer, then one fixer. Session worktrees stay for local tests.

Done is one ready pull request per affected repo, tickets linked back. Watching checks, merging, and babysitting stay with you.

The steps and role prompts live in the skill.

## Skills

[`/ayvbrg-mode`](skills/ayvbrg-mode/SKILL.md) runs most of these when a step needs them. The table is for when you want one directly.

```
/how do we cancel runs? Do we have an n+1 when we look up every run to cancel?
```

```
/interrogate review this PR.
```

<details>
<summary>All skills</summary>

| Skill | Use it when |
| --- | --- |
| [`/access-production-data`](skills/access-production-data/SKILL.md) | A production database, analytics store, telemetry system, flag, or migration is in reach. |
| [`/ayvbrg-mode`](skills/ayvbrg-mode/SKILL.md) | A task in front of you that needs rigor. |
| [`/architect`](skills/architect/SKILL.md) | Code is about to cross a function boundary and the shape is still unset. |
| [`/arena`](skills/arena/SKILL.md) | One attempt would lock in the wrong shape. N candidates, one base, graft the rest in. |
| [`/article-writing`](skills/article-writing/SKILL.md) | Long-form prose that has to sound like a given voice. |
| [`/automate-me`](skills/automate-me/SKILL.md) | You want your own `-mode` skill, drafted from how you have actually worked. |
| [`/babysit`](skills/babysit/SKILL.md) | Watch one GitHub pull request until it is merge-ready. Stop short of merging. |
| [`/blast-radius`](skills/blast-radius/SKILL.md) | A small-looking change, and you want the one fact it is safe because of proven by running code. |
| [`/claude-code-cli`](skills/claude-code-cli/SKILL.md) | One bounded task delegated to Claude Code. |
| [`/code-review`](skills/code-review/SKILL.md) | A PR, branch, or diff against repository standards and its spec. |
| [`/codebase-design`](skills/codebase-design/SKILL.md) | Module interfaces, ownership, seams, or testability. |
| [`/codex-cli`](skills/codex-cli/SKILL.md) | One bounded task delegated to Codex CLI. |
| [`/commit-push`](skills/commit-push/SKILL.md) | Commit locally, or publish a branch and open or update its pull request. |
| [`/context7-docs`](skills/context7-docs/SKILL.md) | Implementation depends on current library, framework, or SDK docs. |
| [`/create-verification-skill`](skills/create-verification-skill/SKILL.md) | Generate a project-local skill that drives the real app and captures evidence. User-invoked. |
| [`/cursor-sdk`](skills/cursor-sdk/SKILL.md) | One bounded task delegated to a local Cursor SDK agent. |
| [`/design-taste-frontend`](skills/design-taste-frontend/SKILL.md) | A frontend that must not read as templated UI. |
| [`/deslop`](skills/deslop/SKILL.md) | Strip machine-written residue from a diff before commit or review. |
| [`/diagnosing-bugs`](skills/diagnosing-bugs/SKILL.md) | A hard bug or a performance regression, from reproduction to root cause. |
| [`/dispatching-parallel-agents`](skills/dispatching-parallel-agents/SKILL.md) | Two or more workstreams with no shared mutable state and no ordering. |
| [`/domain-modeling`](skills/domain-modeling/SKILL.md) | Terminology, domain models, CONTEXT.md files, or ADRs. |
| [`/eli5`](skills/eli5/SKILL.md) | A dead-simple picture explainer of how something works. |
| [`/exa-web-search`](skills/exa-web-search/SKILL.md) | Current information from the web, or full content from known URLs. |
| [`/figure-it-out`](skills/figure-it-out/SKILL.md) | No bundled playbook fits. Designs a rigorous playbook for the task. |
| [`/frontend-design`](skills/frontend-design/SKILL.md) | New or reshaped UI that needs an intentional visual direction. |
| [`/gemini-api-dev`](skills/gemini-api-dev/SKILL.md) | Building against Gemini API hosted models and current SDKs. |
| [`/genmedia`](skills/genmedia/SKILL.md) | Search, inspect, run, or manage fal.ai endpoints with the genmedia CLI. |
| [`/grill-me`](skills/grill-me/SKILL.md) | A relentless interview to sharpen a plan or design. |
| [`/grill-with-docs`](skills/grill-with-docs/SKILL.md) | The same interview, and it writes ADRs and a glossary as you go. |
| [`/grilling`](skills/grilling/SKILL.md) | Stress-test a plan, decision, or idea. |
| [`/handoff`](skills/handoff/SKILL.md) | Compact this conversation into a document another agent can pick up. |
| [`/how`](skills/how/SKILL.md) | A walkthrough of how a subsystem works, and where new code should live. |
| [`/improve-codebase-architecture`](skills/improve-codebase-architecture/SKILL.md) | Scan for deepening opportunities, then grill through the one you pick. |
| [`/interrogate`](skills/interrogate/SKILL.md) | A diff you want several models to try to break before it ships. |
| [`/local-search`](skills/local-search/SKILL.md) | Search any tree for text, find files, match code by shape, or size an unfamiliar directory. |
| [`/make-pr-easy-to-review`](skills/make-pr-easy-to-review/SKILL.md) | Clean up a pull request for reviewers without changing behavior. User-invoked. |
| [`/maintain-verification-skill`](skills/maintain-verification-skill/SKILL.md) | Audit a project's verification skill and feature map against the live app. User-invoked. |
| [`/minimalist-ui`](skills/minimalist-ui/SKILL.md) | Clean editorial-style interfaces. Warm monochrome, typographic contrast, flat bento grids. |
| [`/no-comments`](skills/no-comments/SKILL.md) | Send a diff to `comment-sicko` and act on what it kills. User-invoked. |
| [`/obsidian`](skills/obsidian/SKILL.md) | Search, read, or write the Obsidian vault, including backlinks, Bases, and Canvas. |
| [`/opencode-cli`](skills/opencode-cli/SKILL.md) | One bounded task delegated to OpenCode CLI. |
| [`/playwright-cli`](skills/playwright-cli/SKILL.md) | Browser automation, page tests, or Playwright tests. |
| [`/prototype`](skills/prototype/SKILL.md) | A throwaway sketch to see whether a state model or a UI feels right. |
| [`/reflect`](skills/reflect/SKILL.md) | A session taught you something durable. Routes each learning to a skill edit. |
| [`/research`](skills/research/SKILL.md) | A fact from outside this repo, filed in the shared research vault. |
| [`/resolving-merge-conflicts`](skills/resolving-merge-conflicts/SKILL.md) | An in-progress Git merge or rebase conflict. |
| [`/setup-ayvbrg-stack`](skills/setup-ayvbrg-stack/SKILL.md) | First-time repo setup plus model-route refresh from each runtime's live catalog. User-invoked. |
| [`/show-me-your-work`](skills/show-me-your-work/SKILL.md) | Long, autonomous, or step-away work that needs a reviewable decision trail. |
| [`/swarm`](skills/swarm/SKILL.md) | Fan-out past two workers across slices or races, then one report. |
| [`/tdd`](skills/tdd/SKILL.md) | Build or fix behavior test-first. Failing test, then the change. |
| [`/teach`](skills/teach/SKILL.md) | You want to learn a skill or a concept in this workspace. |
| [`/to-spec`](skills/to-spec/SKILL.md) | Turn the current conversation into a published spec. |
| [`/to-tickets`](skills/to-tickets/SKILL.md) | Break a plan or spec into tracer-bullet tickets with blocking edges. |
| [`/triage`](skills/triage/SKILL.md) | Move issues and external PRs through categorise, verify, grill, and brief. |
| [`/unslop`](skills/unslop/SKILL.md) | Cut AI tells from writing a human will read. |
| [`/wait-what`](skills/wait-what/SKILL.md) | The last message did not land. Re-pitch it. |
| [`/wayfinder`](skills/wayfinder/SKILL.md) | Work larger than one session, mapped as decision tickets on the issue tracker. |
| [`/why`](skills/why/SKILL.md) | Why it was built this way. Queries source control, trackers, docs, chat, and telemetry. |
| [`/wizard`](skills/wizard/SKILL.md) | Steps only a human can perform. Credentials, dashboards, one-off migrations. |
| [`/work-until-done`](skills/work-until-done/SKILL.md) | Implement a spec and its tickets to one ready pull request per affected repo. User-invoked. |
| [`/workflow-from-chats`](skills/workflow-from-chats/SKILL.md) | Extract durable working preferences from recent chats. User-invoked. |
| [`/writing-clearly-and-concisely`](skills/writing-clearly-and-concisely/SKILL.md) | Prose a human will read. Strunk on docs, commits, errors, and UI copy. |
| [`/writing-for-agents`](skills/writing-for-agents/SKILL.md) | A skill, an AGENTS.md, or any document an agent consumes. |
| [`/zoom-out`](skills/zoom-out/SKILL.md) | Explain a change or subsystem so a person actually understands it. |

</details>

### Examples

Type [`/ayvbrg-mode`](skills/ayvbrg-mode/SKILL.md) for a task. Type [`/work-until-done`](skills/work-until-done/SKILL.md) for a spec and its tickets. A few other skills you reach for directly.

<details>
<summary>All the examples</summary>

```
bug fix:           /ayvbrg-mode this PR has a subtle bug where the scroll drifts every 750ms even
                   when idle. Repro first, then fix and verify.
feature:           /ayvbrg-mode build a small feature behind a feature flag. Verify it really works.
prototype:         /ayvbrg-mode build two prototypes of the markdown renderer so we can compare.
                   Spawn an agent for each.
dotfiles:          /ayvbrg-mode add ripgrep to the Nix CLI packages and prove the rebuilt machine
                   has it.
overnight run:     /work-until-done
spec:              /work-until-done docs/specs/billing.md
babysit:           /ayvbrg-mode check on PR 123. Anything outstanding?
figure it out:     /ayvbrg-mode I'm stepping away. Migrate every caller from the synchronous store
                   to the new async one, keeping behavior identical.
how:               /how do we cancel runs? Do we have an n+1 when we look up every run to cancel?
why:               /why is this feature flag not on yet?
architect:         Design this instrumentation to be high signal with no false positives. /architect
                   this first.
arena:             /arena take my prompt to the arena verbatim. I want to compare their proposals
                   with yours.
swarm:             /swarm check every package under packages/ against its check.sh. One worker per
                   package. One report.
interrogate:       /interrogate review this PR.
tdd:               /tdd implement
deslop:            /deslop the branch against main before I open the PR.
no-comments:       /no-comments before I open the PR.
unslop:            Can we unslop and tighten the new changes?
reflect:           /reflect that took too long. Capture what we learned so the next run doesn't
                   repeat it.
show-me-your-work: /show-me-your-work keep a decision trail I can review when I'm back.
automate-me:       /automate-me
```

</details>

## Subagents

Spawn `ayvbrg-agent` from a parent agent. It reads [`ayvbrg-mode`](skills/ayvbrg-mode/SKILL.md) in full, including the inline principles index, before doing any work. A general-purpose agent skips that read and drifts.

[`/ayvbrg-mode`](skills/ayvbrg-mode/SKILL.md) and `ayvbrg-agent` route through the same wrapper. Each runtime has its own catalog format, so the definition files differ.

| Runtime | Definition | Linked at |
| --- | --- | --- |
| Cursor | [`agents/cursor/ayvbrg-agent.md`](agents/cursor/ayvbrg-agent.md) | `~/.cursor/agents/ayvbrg-agent.md` |
| Claude Code | [`agents/claude/ayvbrg-agent.md`](agents/claude/ayvbrg-agent.md) | `~/.claude/agents/ayvbrg-agent.md` |
| Codex | [`agents/codex/ayvbrg-agent.toml`](agents/codex/ayvbrg-agent.toml) | Copied to `~/.codex/agents/ayvbrg-agent.toml` at activation. Codex refuses symlinked role files. |
| OpenCode | [`../opencode/agents/ayvbrg-agent.md`](../opencode/agents/ayvbrg-agent.md) | under `~/.config/opencode`, which is a whole-directory link |

A workflow skill that names its own agent for diverse-model review keeps that agent. The rest of ayvbrg-mode work spawns `ayvbrg-agent`.

Spawn `ci-watcher` to monitor pull request checks without filling the parent context with watch output. Its prompt follows the Cursor Team Kit definition. Each runtime uses its supported lower-cost model setting and runs it in the background when the runtime supports a persistent background field.

| Runtime | Definition | Linked at |
| --- | --- | --- |
| Cursor | [`agents/cursor/ci-watcher.md`](agents/cursor/ci-watcher.md) | `~/.cursor/agents/ci-watcher.md` |
| Claude Code | [`agents/claude/ci-watcher.md`](agents/claude/ci-watcher.md) | `~/.claude/agents/ci-watcher.md` |
| Codex | [`agents/codex/ci-watcher.toml`](agents/codex/ci-watcher.toml) | Copied to `~/.codex/agents/ci-watcher.toml` at activation. Codex refuses symlinked role files. |
| OpenCode | [`../opencode/agents/ci-watcher.md`](../opencode/agents/ci-watcher.md) | under `~/.config/opencode`, which is a whole-directory link |

`comment-sicko` deletes narrating comments, banners, commented-out code, and workaround sermons from a diff, and flags the lint suppressions and workaround code behind them as `MUST KILL` reshape targets. It touches comments only and never writes application code, so the parent that wrote the diff evaluates the findings instead of defending its own prose. The definition is [pstack's](https://github.com/cursor/plugins/blob/main/pstack/agents/comment-sicko.md), verbatim. Each runtime gives it the **judgment** model from the repo's `docs/agents/models.md`.

| Runtime | Definition | Linked at |
| --- | --- | --- |
| Cursor | [`agents/cursor/comment-sicko.md`](agents/cursor/comment-sicko.md) | `~/.cursor/agents/comment-sicko.md` |
| Claude Code | [`agents/claude/comment-sicko.md`](agents/claude/comment-sicko.md) | `~/.claude/agents/comment-sicko.md` |
| Codex | [`agents/codex/comment-sicko.toml`](agents/codex/comment-sicko.toml) | Copied to `~/.codex/agents/comment-sicko.toml` at activation. Codex refuses symlinked role files. |
| OpenCode | [`../opencode/agents/comment-sicko.md`](../opencode/agents/comment-sicko.md) | under `~/.config/opencode`, which is a whole-directory link |

Fire it by hand at the end of a change through [`/no-comments`](skills/no-comments/SKILL.md), which owns everything after the report: the audit, the fixes, and the offer to encode a constraint comment as a check. Nothing spawns it automatically. [`/deslop`](skills/deslop/SKILL.md) covers the same comments among other slop and edits the code itself; `comment-sicko` is the independent pass that only proposes deletions.

## Principles

Twenty-one short skills, one principle each. `ayvbrg-mode` indexes them inline and reads that index at task start. The standalone files are there so other skills can reference a principle by name, and so the index can point at the full rule for each.

<details>
<summary>All twenty-one principles</summary>

| Principle | Group | Rule |
| --- | --- | --- |
| [laziness-protocol](skills/principle-laziness-protocol/SKILL.md) | core | Bias toward deletion and the smallest change that solves the problem. |
| [foundational-thinking](skills/principle-foundational-thinking/SKILL.md) | core | Choose core types and data structures before writing logic. |
| [redesign-from-first-principles](skills/principle-redesign-from-first-principles/SKILL.md) | core | Redesign as if the requirement had been foundational from day one. |
| [subtract-before-you-add](skills/principle-subtract-before-you-add/SKILL.md) | core | Remove dead weight first, then build on the simpler base. |
| [build-the-lever](skills/principle-build-the-lever/SKILL.md) | core | Build the script, codemod, or generator that does or proves the work. |
| [exhaust-the-design-space](skills/principle-exhaust-the-design-space/SKILL.md) | core | Build two or three competing sketches before committing to a novel design. |
| [model-the-domain](skills/principle-model-the-domain/SKILL.md) | architecture | Encode the domain in a structure instead of scattered conditionals. |
| [boundary-discipline](skills/principle-boundary-discipline/SKILL.md) | architecture | Concentrate guards at system boundaries. Trust internal types. |
| [type-system-discipline](skills/principle-type-system-discipline/SKILL.md) | architecture | Make illegal states unrepresentable. Parse external data at the boundary. |
| [minimize-reader-load](skills/principle-minimize-reader-load/SKILL.md) | architecture | Cut the layers and the hidden state a reader has to hold. |
| [make-operations-idempotent](skills/principle-make-operations-idempotent/SKILL.md) | architecture | Converge to the same end state however many times the command runs. |
| [migrate-callers-then-delete-legacy-apis](skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | architecture | Migrate every caller and delete the old API in one wave. |
| [separate-before-serializing-shared-state](skills/principle-separate-before-serializing-shared-state/SKILL.md) | architecture | Eliminate sharing first. Serialize only for a real invariant. |
| [experience-first](skills/principle-experience-first/SKILL.md) | product | Choose user delight over implementation convenience. |
| [prove-it-works](skills/principle-prove-it-works/SKILL.md) | verification | Verify against the real artifact. "It compiles" is a proxy. |
| [fix-root-causes](skills/principle-fix-root-causes/SKILL.md) | verification | Reproduce first. Trace each symptom to its cause and fix it there. |
| [sequence-verifiable-units](skills/principle-sequence-verifiable-units/SKILL.md) | verification | Break work into units that each end in a check. Verify each before the next. |
| [outcome-oriented-execution](skills/principle-outcome-oriented-execution/SKILL.md) | verification | Converge on the target architecture, not smooth intermediate states. |
| [guard-the-context-window](skills/principle-guard-the-context-window/SKILL.md) | delegation | Route bulk to subagents. Keep summaries in the main thread. |
| [never-block-on-the-human](skills/principle-never-block-on-the-human/SKILL.md) | delegation | Proceed on reversible work. Present the result. Let the human course-correct. |
| [encode-lessons-in-structure](skills/principle-encode-lessons-in-structure/SKILL.md) | meta | Encode a repeated correction as a lint, a check, a script, or a flag. |

</details>

## Maintain this tree

Edit the source under `$HOME/dotfiles/config/agents`, run `./bootstrap.sh --apply`, then start a new runtime session. The rebuild is the activation boundary for content and link-layout changes.

Use this sequence for instructions, skills, playbooks, and subagent definitions:

1. Start with the [Authoring a skill](skills/ayvbrg-mode/playbooks/authoring-a-skill.md) playbook. It defines invocation, context load, completion criteria, and runtime checks.
2. Edit the repository source. Keep the installed paths as outputs that you inspect, not files that you hand-edit.
3. Update every catalog row or pointer affected by the change. The catalog is complete when every `skills/*/SKILL.md` has one matching README link.
4. Run the repository checks. The change is ready for review when the command exits successfully.

   ```bash
   cd "$HOME/dotfiles"
   ./bootstrap.sh --check
   ```

5. Start a new session in every affected runtime and drive the changed behavior. File existence proves installation. A real invocation proves the runtime can use it.

To remove this setup from a Home Manager installation, delete its entries from [`home/dotfiles.nix`](../../home/dotfiles.nix), rebuild, and confirm the managed links are gone. Preserve `config/agents/` in Git until the replacement works.

## Layout

```text
config/agents/
  AGENTS.md                 always-loaded global instructions
  README.md                 this map
  agents/                   subagents per runtime
    claude/{ayvbrg-agent,ci-watcher,comment-sicko}.md
    cursor/{ayvbrg-agent,ci-watcher,comment-sicko}.md
    codex/{ayvbrg-agent,ci-watcher,comment-sicko}.toml
  skills/                   live at ~/.agents/skills and ~/.claude/skills
    ayvbrg-mode/            playbooks and the principles index
    principle-*/            one leaf skill per principle
    <name>/SKILL.md         everything else
```

The [`communication`](rules/communication.md) skill owns every message that leaves the session: its [`github.md`](rules/github.md) holds titles, pull request bodies, alerts, and review threads, and the skill body holds the Slack and review-comment rules.

## Related configuration

- Runtime entry points and refresh behavior are documented in [What gets installed](#what-gets-installed) and [Verify the live links](#verify-the-live-links).
- The [`research`](skills/research/SKILL.md) skill owns the shared vault location and routes work through its local rules.
- MCP backends that skills call live in [`config/mcporter/mcporter.json`](../mcporter/mcporter.json).
