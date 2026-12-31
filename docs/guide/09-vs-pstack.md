# How ayvbrg-stack differs from pstack

![A crane moves a pstack crate onto a new ayvbrg-stack train while Ayushman directs and the agents load more crates.](./images/09-vs-pstack.jpg)

ayvbrg-stack is a port of [pstack](https://github.com/cursor/plugins/tree/main/pstack), pinned at revision `ca782ed8b3c2`. pstack is a Cursor plugin. I work in T3 Code, Claude Code, and Codex, with several model vendors, so I ported pstack to those tools. This page lists what I kept and what I changed.

## What stayed the same

- The core skills carry the upstream text with local names. `poteto-mode` is `ayvbrg-mode`, and `poteto-agent` is `ayvbrg-agent`.
- The playbooks, principles, `worker.md`, and the review skills follow upstream: interrogate, arena, swarm, architect, how, why, and the rest.
- The model roles keep upstream's names, such as `feature, refactoring`, `arena runners`, and `interrogate reviewers`.

[`pstack-provenance.json`](../../pstack-provenance.json) maps every skill to its upstream path and lists every adaptation.

## What changed, and why

| pstack | ayvbrg-stack | Why |
|---|---|---|
| Cursor's `Task` tool runs subagents | [Delegate](../../skills/delegate/SKILL.md) sends work to T3 Code, Herdr or Rex panes, native subagents, or the `claude`, `codex`, `pi`, and Gemini CLIs | My agents run outside Cursor, and the review panels mix vendors. |
| `/setup-pstack` writes a model rule | [`delegates.md`](../../skills/ayvbrg-mode/references/delegates.md) is the one table, and `/setup-ayvbrg-skills` edits it | There is no Cursor rules file to write. |
| No planning skills. The best spec is code | `grill-with-docs` settles the design and `ayvbrg-plan` writes it to `brain/plans/` | My work spans repos and weeks, and other people pick it up. The spec and tickets are the handoff. |
| Multi-phase plan playbook | Replaced by `ayvbrg-plan`. It writes one spec with a PR table and one ticket per phase, adds the workspace's `verify-*` and `formal-verify-*` checks, and uses Matt Pocock's spec and ticket formats as references | A fresh session can resume the plan from disk. |
| `autopilot-full` and `autopilot-stack` | Kept for a queue of independent PRs, with Delegate owners in workspace worktrees in place of Cursor cloud agents, `gh` only, and the workspace's `verify-*` and `formal-verify-*` skills in the live lane. Full-send and Full-stop add Matt Pocock's implement-spec ticket queue for a written plan: a fresh implementer per ticket, a serial merger, one integration PR | One verified PR per plan is easier for reviewers than a stack of partial PRs. |
| Grilling is a chat interview | Each round is an HTML page with an exhibit and a recommended answer for every decision | I answer faster by clicking through decisions than by reading long chat messages. |
| Upstream automatic checkpoint every few hours | Removed. Only your own checkpoints apply | An unattended run should not stop to ask. |
| Personal `-mode` skills from `/automate-me` | `/automate-me` writes a workspace playbook under `docs/agents/playbooks/` | Shared workflows belong to the workspace, not to one person. |
| `typescript-best-practices` | Removed. The type-system-discipline principle stands alone | Fewer overlapping skills. |
| Babysit for Cursor and Bugbot | Babysit on `gh` and T3 PR watches, with review-scope rules from tstack | My PRs live on GitHub, with several review bots. |
| `make-bot-ui` creates the routine and takes the sender key inside Cursor | [`make-bot-ui`](../../skills/make-bot-ui/SKILL.md) is shipped. The webhook routine is still created in the Grok Bot client. In T3 the sender key arrives through `request_secret` as a file, and the local server posts the webhook | The page is useful from T3, Claude Code, and Codex. Other Cursor automations stay out. |

## What I added

- **Planning and memory:** `ayvbrg-plan`, `brain`, `meditate`, `ruminate`, and `setup-ayvbrg-skills`.
- **Matt Pocock's skills:** `codebase-design`, `domain-modeling`, `grill-with-docs`, `grilling`, `improve-codebase-architecture`, `prototype`, `research`, and `writing-for-agents`.
- **PR work:** `file-pr` and `leaving-pr-comments` from tstack, plus `takeover`, `modernize`, `make-pr-easy-to-review`, and `pr-review-canvas`.
- **Understanding:** `teach-me`, `socratic-tutor` from Jane Street, `show-me`, and `ketchup-video`.
- **Design:** the interface skills from Jakub Krehel (`better-*`, `variant`, `break`, `viewport-audit`, and `interface-review`, among others), nine of Emil Kowalski's skills including `emil-design-eng`, and Mobbin's search and best-practices skills as `mobbin-search` and `mobbin-best-practices`.
- **Tools:** `tools` (Exa and production data), `control-cli`, `control-ui`, `deslop`, and `rex`.

[REFERENCE.md](../../REFERENCE.md) lists every skill with its description.

## Prompts to copy

```text
/ayvbrg-help I know pstack. which ayvbrg-stack skills replace /poteto-mode, /setup-pstack, and autopilot-stack?
```

```text
/ayvbrg-mode compare skills/interrogate with the upstream pstack version at the pinned revision. list every difference and why it exists.
```

Next: [Recipes and pitfalls](10-recipes-and-pitfalls.md).
