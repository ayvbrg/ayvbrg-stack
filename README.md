# ayvbrg-stack

My agent skills for Codex, Claude Code, Gemini, Pi, Cursor, and Grok Build. They are a port of poteto's [pstack](https://github.com/cursor/plugins/tree/main/pstack), with Matt Pocock's [planning skills](https://github.com/mattpocock/skills), runner hooks, and local command line tools added.

pstack is built for Cursor. This port runs on the other CLIs. One agent can call another agent's CLI through [Delegate](skills/delegate/SKILL.md). `ayvbrg-mode` is pstack's `poteto-mode` under my name.

## Install

```bash
git clone https://github.com/ayvbrg/ayvbrg-stack.git
cd ayvbrg-stack
./install.sh
./install.sh check
```

`install.sh` links the skills and rules into `~/.agents`, `~/.claude`, and `~/.gemini/config`. Grok Build reads the skills from `~/.claude/skills` and `~/.agents/skills`. It installs the Codex roles and the Claude Code and Cursor agent roles. Edits in the checkout take effect through the links. Run `./install.sh` again after you edit a Codex role, because the script copies those files.

The script also installs two command packages with `uv tool install --editable`:

| Package | Commands |
|---|---|
| [`tools/ayws`](tools/ayws/README.md) | `ayws`, which manages a multi-repo workspace and its task worktrees |
| [`tools/desk`](tools/desk/README.md) | `desk`, which sees and controls desktop apps |
| [`tools/hooks`](tools/hooks/README.md) | `ayvbrg-hook`, which answers runner hooks, and `slop-check`, which scores prose |
| [`tools/net-loc`](tools/net-loc/README.md) | `net-loc`, which counts the lines of code a branch adds |
| [`tools/t3-thread`](tools/t3-thread/README.md) | `t3-thread`, which lists, exports, and summarizes T3 Code threads |

`ayvbrg-hook wire` then registers the hooks with Claude Code, Codex, Antigravity, and Grok. Grok reads its hooks from `~/.cursor/hooks.json`. The hooks enforce each project's `.agents/hooks/rules.toml` and the global [`hooks/rules.toml`](hooks/rules.toml). They also load project text at session start and nudge the agent at fixed points in a session. [hooks/README.md](hooks/README.md) has a table of each hook, when it runs, and what the agent gets.

## Get started

1. Run [`/setup-ayvbrg-skills`](skills/setup-ayvbrg-skills/SKILL.md) once per workspace. It writes defaults for plans, domain docs, and worktrees under `docs/agents/`.
2. Start any task that needs rigor with [`/ayvbrg-mode`](skills/ayvbrg-mode/SKILL.md). In Codex, type `$ayvbrg-mode`.

```text
/ayvbrg-mode Add resumable uploads. Verify recovery after an app restart
and open a PR with the evidence.
```

`ayvbrg-mode` matches the task to a playbook, such as bug fix, feature, perf, or babysit. It calls the other skills as the playbook's steps need them. If you don't know which skill fits a task, ask [`/ayvbrg-help`](skills/ayvbrg-help/SKILL.md).

## Skills to call directly

| skill | use it when |
|---|---|
| [`/how`](skills/how/SKILL.md) | you want a traced walkthrough of how a subsystem works. |
| [`/why`](skills/why/SKILL.md) | you want the reason for a design, taken from commits and PRs. |
| [`/architect`](skills/architect/SKILL.md) | you want the interface and module shape settled before you write code. |
| [`/interrogate`](skills/interrogate/SKILL.md) | you want several models to try to break a diff. It keeps only the findings that a run proves. |
| [`/teach-me`](skills/teach-me/SKILL.md) | you want to understand how a change works and why it was built that way. |
| [`/grill-with-docs`](skills/grill-with-docs/SKILL.md) | you want a plan stress-tested. It writes ADRs and glossary terms as you answer. |
| [`/bro`](skills/bro/SKILL.md) | you want the last reply restated in plain words. |

[The guide](docs/guide/README.md) walks through how I use these skills, page by page. [REFERENCE.md](REFERENCE.md) lists every skill and playbook.

## Plans

1. If the design has open decisions, run [`grill-with-docs`](skills/grill-with-docs/SKILL.md).
2. When you are happy with it, run [`ayvbrg-plan`](skills/ayvbrg-plan/SKILL.md). It writes `brain/plans/<slug>/spec.md`, adds tickets when the work needs several phases or PRs, and stops before any code.
3. Tell `ayvbrg-mode` to `dispatch plan <slug>`.

For a plan with one PR, the dispatch runs [Full-stop](skills/ayvbrg-mode/playbooks/full-stop.md). For several PRs it runs [Autopilot-stack](skills/ayvbrg-mode/playbooks/autopilot-stack.md). Both stop at verified PRs for you to merge. If your request allows merges, it runs [Full-send](skills/ayvbrg-mode/playbooks/full-send.md) or [Autopilot-full](skills/ayvbrg-mode/playbooks/autopilot-full.md) instead.

## Memories

[`brain`](skills/brain/SKILL.md) keeps what your agents learn in `brain/memories/`, as Markdown notes linked with `[[wikilinks]]`. Agents save a correction when you make it. Run [`meditate`](skills/meditate/SKILL.md) to prune notes and [`ruminate`](skills/ruminate/SKILL.md) to find lessons in old sessions. Both propose changes and wait for your approval. [Set up a brain](skills/brain/references/setup.md) covers a new project.

## Models

Edit [the delegation table](skills/ayvbrg-mode/references/delegates.md) to choose the model, effort, and runner (`pi`, `codex`, or `claude-code`) for each role. Delegate converts each row to the active runner's flags.

## Develop

```bash
uv run --no-project check-catalog.py
```

The checker validates skill metadata, links, provenance, and the catalog in `REFERENCE.md`. After you change a skill description, run it with `--write-index`.

## Credits

- [pstack](https://github.com/cursor/plugins/tree/main/pstack) by poteto, under the [MIT license](PSTACK-LICENSE).
- [mattpocock/skills](https://github.com/mattpocock/skills), under the [MIT license](MATT-POCOCK-LICENSE).
- The `grilling` page runtime from [html-plan](https://github.com/anthropics/claude-plugins-community/tree/main/html-plan), under the [Apache 2.0 license](HTML-PLAN-LICENSE).
- `frontend-design` from [anthropics/skills](https://github.com/anthropics/skills), under the Apache 2.0 license in its directory.
- The design skills from [jakubkrehel/skills](https://github.com/jakubkrehel/skills), [emilkowalski/skills](https://github.com/emilkowalski/skills), and [mobbin/skills](https://github.com/mobbin/skills), under the MIT license in each skill's directory. [The Design UI guide page](docs/guide/13-design-ui.md) shows how they fit together.
- `socratic-tutor` from [janestreet/agent_skills](https://github.com/janestreet/agent_skills/tree/master/socratic-tutor), under the MIT license in its directory.
- The [Python coding patterns rule](rules/python-coding-patterns.md) and the [write-summary](skills/write-summary/SKILL.md), [write-docs](skills/write-docs/SKILL.md), and [write-prose](skills/write-prose/SKILL.md) skills from Answer.AI's [aai-pyskills](https://github.com/AnswerDotAI/aai-pyskills), and the hook ideas in `ayvbrg-hook` from Answer.AI's [aai-coding](https://github.com/AnswerDotAI/aai-coding), under the [Apache 2.0 license](ANSWERAI-LICENSE).

[`pstack-provenance.json`](pstack-provenance.json) maps each skill to its upstream source and lists the local changes.
