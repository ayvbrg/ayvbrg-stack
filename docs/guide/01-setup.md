# Set up ayvbrg-stack

In this page you install the skills, choose a model for each role, and lay out a workspace that agents can find their way around.

## Install the skills

```bash
git clone https://github.com/ayvbrg/ayvbrg-stack.git
cd ayvbrg-stack
./install.sh
./install.sh check
```

`install.sh` creates these links and copies:

| Source | Installed at | Form |
|---|---|---|
| `skills/` | `~/.agents/skills`, `~/.claude/skills`, `~/.gemini/config/skills`, `~/.grok/skills` | symlink of the directory |
| `skills/<name>` | `~/.cursor/skills/<name>` | one symlink per skill, so other Cursor skills stay |
| `rules/` | `~/.agents/rules` | symlink |
| `hooks/rules.toml` | `~/.config/agents/rules.toml` | symlink |
| `agents/claude-code/*.md` | `~/.claude/agents/` and `~/.cursor/agents/` | symlink |
| `agents/codex/*.toml` | `~/.codex/agents/` | copy |
| `tools/ayvbrg-hooks/` | `uv tool install --editable`, which puts `ayvbrg-hook` and `slop-check` in `~/.local/bin` | editable install |
| `tools/ayvbrg-tools/` | `uv tool install --editable`, which puts `ayws`, `t3-thread`, and `net-loc` in `~/.local/bin` | editable install |
| `ayvbrg-hook` hooks | `~/.claude/settings.json`, `~/.codex/hooks.json`, `~/.gemini/config/plugins/ayvbrg/`, `~/.cursor/hooks.json`, `~/.grok/hooks/ayvbrg.json` | merged into existing hooks. The Grok terminal file uses Claude's event names |
| `hooks/pi/ayvbrg-hooks.ts` | `~/.pi/agent/extensions/` | symlink |

The [hooks reference](../../hooks/README.md) says what each hook does, when each runner calls it, and what the agent gets. Codex asks you to trust its new hooks the next time it starts.

Edits to skills take effect through the links. Run `./install.sh` again after you edit a Codex role, because the script copies those files. Codex rejects symlinked role files, so the script copies them.

`./install.sh check` exits with an error when a link is missing or points somewhere else.

## Install the CLIs your models need

ayvbrg-stack sends work to other models through [Delegate](../../skills/delegate/SKILL.md). Each row in the model table names a runner, and that runner's CLI must be installed and signed in:

- `claude-code` needs the `claude` CLI.
- `codex` needs the `codex` CLI.
- `antigravity` needs the Antigravity CLI for Gemini.
- `pi` needs the `pi` CLI.

You need only the runners your table uses. When a runner is missing, Delegate reports it and stops. It doesn't switch to another model on its own.

## Choose models

The model for each role lives in one table, [`delegates.md`](../../skills/ayvbrg-mode/references/delegates.md). My defaults:

| Role | Model | Runner |
|---|---|---|
| feature, refactoring, bug-fix, perf-issue, hillclimb | Opus 5.5, effort high | claude-code |
| judgment and prose, swarm workers | Opus 5.5, effort high | claude-code |
| research | Opus 5.5, effort medium | claude-code |
| arena runners | Opus 5.5, Gemini 4 Neon, Fable 5.2 | claude-code, antigravity |
| arena cross-judge pool | Opus 5.5, Gemini 4 Neon | claude-code, antigravity |
| interrogate reviewers | Opus 5.5 and Gemini 4 Neon | claude-code, antigravity |

Panels use models from different vendors on purpose. Two models from the same vendor tend to miss the same bugs.

Edit the table directly, or run [`/setup-ayvbrg-skills`](../../skills/setup-ayvbrg-skills/SKILL.md) and ask it to change a row. A model you name in one session overrides the table for that session only.

## Connect external services through mcporter

Skills reach web search, library docs, databases, telemetry, and ticket systems through [mcporter](https://github.com/openclaw/mcporter), a CLI that lists and calls MCP servers from the shell. No MCP server is loaded into every session. An agent calls one only when a step needs it, and every harness shares the same config.

```bash
mcporter --config ~/.config/mcporter/mcporter.json list exa --brief
mcporter --config ~/.config/mcporter/mcporter.json call exa.web_search_exa --args '{"query":"..."}' --output json
```

The skills discover each server's live tool schema with `mcporter list <server>.<tool> --schema` before they call it, so a changed tool doesn't break a cached prompt. [`exa-web-search`](../../skills/exa-web-search/SKILL.md), [`context7-docs`](../../skills/context7-docs/SKILL.md), and [`access-production-data`](../../skills/access-production-data/SKILL.md) work this way. Keep credentials in your login shell's environment, never in the config file you commit.

## Set up a workspace

Run `/setup-ayvbrg-skills` once in each repository or workspace. It needs no interview. It reads what exists and writes defaults for anything missing:

- `docs/agents/issue-tracker.md` points the plan skills at a local `.plans/` folder.
- `docs/agents/domain.md` says where the glossary and ADRs live.
- `docs/agents/worktrees.md` says where worktrees go. The default is `.worktrees/{task}-{id}`.
- `AGENTS.md` gets an `## Agent skills` block that links these files.

## The workspace layout I use

I run every agent session from one Git repository that holds no product code. I call it the home repo. It versions everything the agents share, and it clones the product repositories underneath it:

```text
home-repo/
|-- AGENTS.md              map of the workspace; CLAUDE.md contains only @AGENTS.md
|-- GLOSSARY.md            domain terms, kept current by grill-with-docs
|-- CODING_STANDARDS.md    judgment calls that no linter makes
|-- docs/
|   |-- TOC.md             one line per doc: what it is and when to read it
|   |-- adr/               architecture decision records
|   `-- agents/            tracker, worktree, and verification rules, and playbooks/
|-- .agents/skills/        skills that only make sense in this workspace
|-- .plans/                drafts/ next/ open/ done/ discarded/
|-- memory/                MEMORY.md plus one file per topic
|-- repos/<repo>/          read-only clones of origin/main, used as worktree anchors
`-- workspaces/<task>/<repo>/   one folder per task, one worktree per repo
```

Three rules keep this layout working:

- Agents read `docs/TOC.md` first and open only the documents whose read condition matches the task. Don't load every document into every session.
- Nobody edits `repos/`. Each task gets its own worktree under `workspaces/<task>/`. A task that touches three repositories has three worktrees in one task folder.
- A script creates every worktree. Mine links the ignored `.env` files from the anchor clone and refuses to overwrite anything. Each implementation agent gets its own worktree from the same script. Host-managed worktrees, such as those that T3 Code or Claude Code create, end up in places the rest of the tooling can't find.

To use this layout, override the default in `docs/agents/worktrees.md`:

```text
Root: workspaces
Format: {task}/{repo}
```

## Prompts to copy

```text
/setup-ayvbrg-skills set up this repo. put worktrees under workspaces/{task}/{repo}.
```

```text
/setup-ayvbrg-skills switch research to Opus 5.5 at high effort.
```

```text
/ayvbrg-help I just installed ayvbrg-stack. give me the prompt to check every runner in delegates.md is signed in.
```

```text
use mcporter to list the tools on the signoz server, then find the error logs for this request id in the last hour.
```

Next: [Route work through `/ayvbrg-mode`](02-ayvbrg-mode.md).
