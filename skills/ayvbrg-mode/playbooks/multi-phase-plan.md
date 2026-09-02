# Multi-phase or multi-PR plan

**You own the plan, not the code. The plan is a checklist an owner runs box by box and the operator audits from the evidence.** For work that spans phases or stacked PRs. The plan is the deliverable. Do not implement.

1. When the change is one or two files with an obvious approach, skip the plan. Say so and stop.
2. Settle open questions by prototype before you write. For a question about layout, timing, behavior, or whether an API works, run `playbooks/prototype.md`. Keep the branch, the SHA, and the screenshots for Appendix A. Ask the operator only about a product or preference call that no run can settle. Give options (the **never-block-on-the-human** principle skill).
3. Run the **to-spec** skill. Its approved, published spec owns the problem, solution, scope, implementation decisions, and testing seams. Keep its tracker reference.
4. Run the **to-tickets** skill and pass the published spec reference. Its approved tickets own the work breakdown and blocker graph. Keep every ticket reference in dependency order.
5. Use the Cheap explorer role in `../references/delegates.md` for each exploration slice. Each returns file pointers, conventions, test commands, and entry points.
6. Copy and fill the skeleton below. Write one section per approved ticket and map it to one pull request. Preserve the ticket's scope and blockers. Each pull request ends in evidence per **principle-prove-it-works**. Name `autopilot-full`, `autopilot-stack`, or `orchestrate` as the execution playbook.
7. Run the **writing-for-agents** skill. Then run the **unslop** skill. Keep the body in one Diátaxis mode: how-to. Put explanation and reference material in the appendices. Do not use abstract metaphors. Write like Hemingway. Each heading states a task or finding. Do not use long dashes or mid-sentence colons.
8. Hand back the spec reference, ticket graph, and plan path, then stop. Execution starts on the operator's explicit go, under the execution playbook the plan names.

**Verification.** The skeleton owns one rule: a pull request passes only when its unit, live, and performance checks pass. Live verification uses ten `swarm` lanes with the Cheap explorer role from `../references/delegates.md`. Each lane names a scenario, artifact, and pass predicate. Interaction changes require operator review with screenshots and video.

**Control skill.** Pick it by surface. For browser, Electron, and web UIs, run the **playwright-cli** skill. For CLIs and TUIs, use the repo's verification skill. If none exists, run the **create-verification-skill** skill. Native mobile uses the repo's simulator-driving skill. A PR that touches two surfaces gets lanes on both. A surface with no control skill is a risk in Appendix C, and its live block still names how each lane drives it.

````markdown
# <Program> plan

<Under ten lines. What changes, for whom, the rule the program enforces, and the ticket and PR ids in dependency order.>

## How to read this

One box is one unit of work. Every box names the evidence that checks it. A nested box is a sub-step of the box above it. Check a box only when its evidence exists, a file, a log line, a screenshot, a test run, or a SHA. The body is a how-to. The appendices explain and record.

Source spec: `<tracker reference>`.

Approved tickets: `<tracker references in dependency order>`.

The program runs `config/agents/skills/ayvbrg-mode/playbooks/<execution playbook>.md`. <Who merges, and which tickets or PRs are the operator's items that stop at merge-ready.>

This plan's verification rule is unit, live, and performance checks all passing.

## Program checklist

### Execution contract

- [ ] State the spec, ticket graph, execution playbook, and plan to the operator. Start only on explicit go.
- [ ] Copy the ticket blocker graph here. Name each pull request's file boundary and operator review gate.
- [ ] Run the owner lifecycle, audit tick, status report, and terminal condition from `<execution playbook>` without restating them here.
- [ ] Apply `opening-a-pr.md` and `bugbot-triage.md` to every pull request.
- [ ] Apply the execution playbook's verdict and merge rule at the exact head SHA.
- [ ] Drive each live lane through the matching control skill and save its evidence under `/tmp/swarm-<pr-id>/worker-<n>/`.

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

**Verify, unit.**

- [ ] <Test file and the case it gains.> Run `<command>`.

**Verify, live.** Ten swarm lanes at the pull request head, using the Cheap explorer role.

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

**Verify, perf.**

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
