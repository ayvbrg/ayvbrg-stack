### Multi-phase or multi-PR plan

**You own the plan, not the code. The plan is a checklist an owner runs box by box and the operator audits from the evidence.** For work that spans phases or stacked PRs. The plan is the deliverable. Do not implement.

1. When the change is one or two files with an obvious approach, skip the plan. Say so and stop.
2. Settle open questions by prototype before you write. For a question about layout, timing, behavior, or whether an API works, run `playbooks/prototype.md`. Keep the branch, the SHA, and the screenshots for Appendix A. Ask the operator only about a product or preference call that no run can settle. Give options (the **never-block-on-the-human** principle skill).
3. Call the Skill tool with `to-spec`. Its approved, published spec owns the problem, solution, scope, implementation decisions, and testing seams. Keep its tracker reference.
4. Call the Skill tool with `to-tickets` and pass the published spec reference. Its approved tickets own the work breakdown and blocker graph. Keep every ticket reference in dependency order.
5. Call the Skill tool with `omp-cli` for each exploration slice. Use model `opencode-go/glm-5.3-flash` with effort `high` (the **guard-the-context-window** principle skill). Each explorer returns file pointers, conventions, test commands, and entry points. No inlined dumps.
6. Copy the skeleton below into the plan file and fill every placeholder. Unless the operator names a path, write the file under the agent store's `docs/`. Keep every heading and sub-block in order. Write one section per approved ticket and map it to one eventual PR. Preserve the ticket's scope and blockers. Add only the implementation details, evidence, review gate, and PR mechanics needed to execute it. Each PR is one verifiable change with its own evidence (the **sequence-verifiable-units** principle skill). Name the execution playbook in **How to read this**. Pick between `playbooks/autopilot-full.md` and `playbooks/autopilot-stack.md` per the rule at the end of `playbooks/autopilot-stack.md`. A standing program takes `playbooks/orchestrate.md`.
7. Call the Skill tool with `writing-for-agents`. Then Call the Skill tool with `unslop`. Keep the body in one Diátaxis mode: how-to. Put explanation and reference material in the appendices. Do not use abstract metaphors. Write like Hemingway. Each heading states a task or finding. Do not use long dashes or mid-sentence colons.
8. Hand back the spec reference, ticket graph, and plan path, then stop. Execution starts on the operator's explicit go, under the execution playbook the plan names.

**Verification.** Tests alone are not sufficient verification. A PR is verified only when its unit, live, and perf boxes are all checked (the **prove-it-works** principle skill). That sentence is the verification rule. Every verification block opens with it. The live block is mandatory. Call the Skill tool with `swarm` and run ten lanes at the PR head. Use swarm's default `omp-cli` delegate with model `opencode-go/glm-5.3-flash` and effort `high`. Each lane drives the real surface through its control skill. Each lane is one box with a concrete scenario, the screenshot it saves, and its pass predicate. The perf block names the metric, the probe, the trunk baseline measured first, and the rule with the number that fails. A PR that changes an interaction is review-gated. The operator reviews it in chat with screenshots and a video before merge. A PR that changes no interaction writes `**Review gate.** None. <PR id> is not review-gated.` and no boxes under it.

**Control skill.** Pick it by surface. For browser, Electron, and web UIs, Call the Skill tool with `playwright-cli`. For CLIs and TUIs, use the repo's verification skill. If none exists, Call the Skill tool with `create-verification-skill`. Native mobile uses the repo's simulator-driving skill. A PR that touches two surfaces gets lanes on both. A surface with no control skill is a risk in Appendix C, and its live block still names how each lane drives it.

````markdown
# <Program> plan

<Under ten lines. What changes, for whom, the rule the program enforces, and the ticket and PR ids in dependency order.>

## How to read this

One box is one unit of work. Every box names the evidence that checks it. A nested box is a sub-step of the box above it. Check a box only when its evidence exists, a file, a log line, a screenshot, a test run, or a SHA. The body is a how-to. The appendices explain and record.

Source spec: `<tracker reference>`.

Approved tickets: `<tracker references in dependency order>`.

The program runs `config/agents/skills/ayvbrg-mode/playbooks/<execution playbook>.md`. <Who merges, and which tickets or PRs are the operator's items that stop at merge-ready.>

Tests alone are not sufficient verification. A PR is verified only when its unit, live, and perf boxes are all checked.

## Program checklist

### Arm the program

- [ ] State the spec, ticket graph, protocol, and plan to the operator, then stop. Start execution only on her explicit go.
- [ ] On her go, write this standing objective to `GOAL.md` in the run directory and re-read it at every audit tick. "<The spec reference, ticket references and blockers, plan path, PR order, verification rule, who merges, and the done condition.>"
- [ ] Read these from trunk at program start. Re-read them at every tick.
  - [ ] `cat ~/.agents/skills/ayvbrg-mode/playbooks/<execution playbook>.md`
  - [ ] `cat ~/.agents/skills/swarm/SKILL.md`
  - [ ] `git show origin/main:<control skill path>`
  - [ ] `cat ~/.agents/skills/ayvbrg-mode/playbooks/opening-a-pr.md`
  - [ ] `cat ~/.agents/skills/<each other leaf skill the program uses>`
- [ ] Arm the 30-minute audit tick. In a local session, a real terminal `/loop`. In a cloud root, a cloud-sleeper wake chain. Never leave the cadence to memory.
- [ ] Use this tick prompt, verbatim. "Re-read the execution playbook from trunk and `GOAL.md`. Audit the operation against both and fix drift in this tick. Probe every active lane and judge progress by side effects only. Stand down a stuck lane and dispatch its replacement now. Then send the operator a status message, whether or not anything changed, with the queue table of ticket, PR, owner, state, and head SHA, the verdicts since the last tick, what merged, open operator gates, and blockers."
- [ ] On the operator's hold or stand-down, send every owner a zero-writes order at once.

### Spawn owners

- [ ] Spawn one owner per approved ticket and its PR with the full lifecycle the execution playbook names.
- [ ] Copy the approved ticket blocker graph here. Start dependent work only after its blockers merge, or base it on the blocker branch when the execution playbook stacks.
  - [ ] <Ticket id / PR id> and <ticket id / PR id> are independent and first. Both branch from `main`.
  - [ ] <Ticket id / PR id> after <blocking ticket id / PR id>.
- [ ] Hold the file boundaries. <Ticket or PR id> touches only `<glob>`.
- [ ] Hold the review gate. <Ticket or PR ids> change an interaction. They wait for the operator's review in chat with screenshots and a video before merge.

### PR mechanics, for every PR

- [ ] Open the PR ready, never draft, with `gh pr create` and `draft: false`, or with Graphite `gt` for a stack.
- [ ] Run the repo's lint and typecheck once before the PR-facing push. Push with hooks on.
- [ ] Call the Skill tool with `deslop` before each commit. Call the Skill tool with `no-comments` before review.
- [ ] Triage every Bugbot and security-reviewer comment per `../references/bugbot-triage.md`.
- [ ] Rebase onto current trunk before babysit and again before the merge-ready report.

### Verdict and merge, for every PR

- [ ] At the merge-ready head SHA, run the swarm per `~/.agents/skills/swarm/SKILL.md`. One gates lane. The ten live lanes from the PR's **Verify, live** block. The perf lane from its **Verify, perf** block. One audit lane that reads the diff and the receipts and distrusts the PR body.
- [ ] Clean only when every lane is `PASS`. Findings go back to the owner. A new head gets a fresh swarm and a fresh verdict.
- [ ] <The merge or append rule from the execution playbook, with the patch-id rule from `playbooks/shipping.md`.>

### Boot recipe, for every live lane

Each live lane runs on its own cloud VM at the PR head. Drive through the repo's control skill: **playwright-cli** for browser UIs, otherwise the verification skill built by **create-verification-skill**.

- [ ] `git fetch origin <head-branch> && git checkout <head SHA>`.
- [ ] <Start the backend and the surface. Wait for ready.>
- [ ] <Deliver input only through the control skill's commands. Name the read-only diagnostics.>
- [ ] Save every screenshot to `/tmp/swarm-<pr-id>/worker-<n>/<slug>.png` and return the paths with the report.

## <Ticket title> (<ticket id> / <PR id or TBD>)

**Depends on.** <Blocking ticket and PR ids, or None.>

**Files.**

- [ ] Edit `<path>`.
- [ ] Create `<path>`.
- [ ] Delete `<path>`.

**Build.**

- [ ] <One change. Name the symbol and the file.>

**You see.**

- [ ] <One observable result, with the exact log line or screen state.>

**Verify, unit.** Tests alone are not sufficient verification. A PR is verified only when its unit, live, and perf boxes are all checked.

- [ ] <Test file and the case it gains.> Run `<command>`.

**Verify, live.** Tests alone are not sufficient verification. A PR is verified only when its unit, live, and perf boxes are all checked. Ten swarm lanes at the PR head, per the boot recipe. Each lane calls `omp-cli` with model `opencode-go/glm-5.3-flash` and effort `high`.

- [ ] Lane 1. <Scenario.> Save `<slug>.png`. Pass when <predicate>.
- [ ] Lane 2. <Scenario.> Save `<slug>.png`. Pass when <predicate>.
- [ ] Lane 3. <Scenario.> Save `<slug>.png`. Pass when <predicate>.
- [ ] Lane 4. <Scenario.> Save `<slug>.png`. Pass when <predicate>.
- [ ] Lane 5. <Scenario.> Save `<slug>.png`. Pass when <predicate>.
- [ ] Lane 6. <Scenario.> Save `<slug>.png`. Pass when <predicate>.
- [ ] Lane 7. <Scenario.> Save `<slug>.png`. Pass when <predicate>.
- [ ] Lane 8. <Scenario.> Save `<slug>.png`. Pass when <predicate>.
- [ ] Lane 9. <Scenario.> Save `<slug>.png`. Pass when <predicate>.
- [ ] Lane 10. <Scenario.> Save `<slug>.png`. Pass when <predicate>.

**Verify, perf.** Tests alone are not sufficient verification. A PR is verified only when its unit, live, and perf boxes are all checked.

- [ ] Metric. <What is measured.>
- [ ] Probe. <The command or procedure, run at trunk and at the head, interleaved.>
- [ ] Baseline. Record the trunk <value> first.
- [ ] Rule. <Head against trunk, with the number that fails.>

**Review gate.** The operator reviews before merge.

- [ ] Copy lane <n> screenshots into `<media path>/<pr-id>-review-<slug>.png`.
- [ ] Record a 30 to 60 second video of the change on a lane VM. Save it as `<media path>/<pr-id>-review.mp4`.
- [ ] Post the screenshots and the video in chat. Stop at merge-ready. Wait for the operator's click.

**Merge.**

- [ ] Root's clean verdict at the exact head SHA.
- [ ] Bugbot triage done.
- [ ] Rebased onto current trunk after the verdict, patch-id unchanged.
- [ ] <The owner squash-merges its own PR, or the root appends the PR to the Graphite stack and the operator lands it.>

## Close the program

- [ ] Every box above is checked with its evidence.
- [ ] Reply to the operator with the report the execution playbook names.

## Appendix A. Prototype evidence

<Each open question a prototype answered, with the branch, the SHA, and the artifact links. Each question that stays unproven.>

## Appendix B. Alternatives rejected

<Each approach weighed and why it lost.>

## Appendix C. Risks

<Each risk with the PR it lands in and what the owner watches.>

## Appendix D. Links and reading list

<Docs to read before editing. Which PRs get `~/.agents/skills/how/SKILL.md` and `~/.agents/skills/interrogate/SKILL.md`. The trail per `~/.agents/skills/show-me-your-work/SKILL.md`.>
````

**Reply:** the spec reference, ticket references and blockers, plan path, PR order, review-gated set, what the prototypes proved, and what stays unproven.
