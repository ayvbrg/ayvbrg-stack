# ayvbrg-stack

My agent skills for Codex, Claude Code, Gemini, and Pi. They are a port of poteto's [pstack](https://github.com/cursor/plugins/tree/main/pstack), with Matt Pocock's [planning skills](https://github.com/mattpocock/skills) and a few local tools added.

pstack is built for Cursor. This port runs on the other CLIs. One agent can call another agent's CLI through [Delegate](skills/delegate/SKILL.md). `ayvbrg-mode` is pstack's `poteto-mode` under my name.

## Install

```bash
git clone https://github.com/ayvbrg/ayvbrg-stack.git
cd ayvbrg-stack
./install.sh
./install.sh check
```

`install.sh` links the skills and rules into `~/.agents`, `~/.claude`, and `~/.gemini/config`. It also links `AGENTS.md` for every harness and installs the Codex and Claude Code agent roles. Edits in the checkout take effect through the links. Run `./install.sh` again after you edit `AGENTS.md` or a Codex role, because the script copies those files.

The script also installs [ayvbrg-hooks](tools/ayvbrg-hooks) and [ayvbrg-tools](tools/ayvbrg-tools/README.md) with `uv tool install --editable` and adds the hooks to Claude Code, Codex, Antigravity, and Pi. The hooks enforce a project's `.agents/hooks/rules.toml`. They block shell commands, MCP tool calls, and file edits it forbids, ask the agent to keep going while a stop check fails, and load a memory file the first time the agent touches a matching path. They also reorient the agent after a compaction or resume, flag question prompts and one-character shortcuts, nudge an agent that has run many tool rounds without writing to you, score final replies with slopometer, and show Answer.AI's chkstyle findings as a hint after Python edits in projects with no formatter config, each finding once per session. `hooks/` also ships `slop-check`. `tools/ayvbrg-tools` ships `ayws` for multi-repo workspaces and their task worktrees, `t3-thread`, and `net-loc`.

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

1. Capture an idea with [`plan-add`](skills/plan-add/SKILL.md).
2. If the plan is unclear, run [`grill-with-docs`](skills/grill-with-docs/SKILL.md).
3. Write the spec and tickets with [`plan-write`](skills/plan-write/SKILL.md).
4. Tell `ayvbrg-mode` to `dispatch plan <plan-id>`.

The dispatch runs [Full-stop](skills/ayvbrg-mode/playbooks/full-stop.md), which stops at a verified PR for you to merge. If your request allows merges, it runs [Full-send](skills/ayvbrg-mode/playbooks/full-send.md) instead.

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
- `socratic-tutor` from [janestreet/agent_skills](https://github.com/janestreet/agent_skills/tree/master/socratic-tutor), under the MIT license in its directory.
- The [Python coding patterns rule](rules/python-coding-patterns.md) and the [write-summary](skills/write-summary/SKILL.md), [write-docs](skills/write-docs/SKILL.md), and [write-prose](skills/write-prose/SKILL.md) skills from Answer.AI's [aai-pyskills](https://github.com/AnswerDotAI/aai-pyskills), and the hook ideas in `ayvbrg-hook` from Answer.AI's [aai-coding](https://github.com/AnswerDotAI/aai-coding), under the [Apache 2.0 license](ANSWERAI-LICENSE).

[`pstack-provenance.json`](pstack-provenance.json) maps each skill to its upstream source and lists the local changes.
