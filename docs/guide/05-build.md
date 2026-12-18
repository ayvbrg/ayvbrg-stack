# Build with delegates

![Ayushman hands a brief to agents building a machine while Dexter reruns the checks and Baymax stress-tests it with a mallet.](./images/05-build.jpg)

In my sessions the parent agent rarely writes the code. It traces the code, decides the shape, writes a brief, and sends the work to a delegate running the model from the table. Then it rereads the diff and reruns the checks itself. In this page you learn that loop.

## The build playbooks

| Playbook | Rule it enforces |
|---|---|
| [Feature](../../skills/ayvbrg-mode/playbooks/feature.md) | Trace the subsystem, run architect, then delegate the code. Delegation is mandatory in this playbook. A change that touches UI gets an `interface-review` before the PR. |
| [Bug fix](../../skills/ayvbrg-mode/playbooks/bug-fix.md) | Every shipped line traces to runtime evidence. Reproduce first, find the mechanism, then fix. The failing repro is committed before the fix. |
| [Refactoring](../../skills/ayvbrg-mode/playbooks/refactoring.md) | Structure changes and behavior doesn't. |
| [Perf issue](../../skills/ayvbrg-mode/playbooks/perf-issue.md) | Every fix ties to a measurement against a baseline. |

The Feature playbook also asks for a throughput checkpoint before delegation: what has to happen first, which workstreams are independent, what state they share, and the smallest safe split.

## How a delegate run works

```mermaid
sequenceDiagram
    participant P as Parent agent
    participant D as Delegate skill
    participant W as Worker, own worktree
    P->>P: Write the brief to a file
    P->>D: Role from delegates.md, brief path
    D->>D: Pick the runner and check the model is available
    D->>W: Kickoff starts with "Read worker.md"
    W->>W: Build, deslop, no-comments, verify
    W-->>P: Head commit and proof
    P->>P: Read the diff and rerun the verification
    P-->>P: Accept, or brief a fresh worker for the fix
```

A brief carries:

- the goal, in the user's words,
- the files the worker owns and must not stray from,
- the constraints and gates,
- what done means and the exact verify commands,
- who may publish: push, open a PR, or post comments,
- the paths to the plan and tracker files.

The first line of every kickoff is `Read ~/.agents/skills/ayvbrg-mode/worker.md before anything else.` That file holds the rules for every worker. The bar in the kickoff is the whole bar. A choice that can be undone needs no question. PRs open ready for review.

[Delegate](../../skills/delegate/SKILL.md) picks the first runner that is available:

1. T3 Code, when the session runs in it.
2. A visible Herdr or Rex pane.
3. The host's native subagent tool.
4. A CLI task.
 When the model in the table is unavailable, it reports that and leaves the slot empty. It doesn't swap in another model.

Two acceptance rules matter most:

- **A confident report is not acceptance.** The parent reads the diff and reruns the verification itself before it accepts.
- **A fix round gets a fresh worker.** The new worker gets a brief that names the defect, the invariant it breaks, and every site where the same invariant appears.

Each implementation worker gets its own worktree, created by the same script as yours. Two workers never share a checkout.

## Have other models attack the work

| Skill | What it does |
|---|---|
| [`/interrogate`](../../skills/interrogate/SKILL.md) | Reviewers from different vendors each try to break the diff in their own worktree. A finding survives only if a run proves it. |
| [`/arena`](../../skills/arena/SKILL.md) | Several models build the same thing. They judge each other's results, and the best parts are combined. |
| [`/swarm`](../../skills/swarm/SKILL.md) | Parallel workers check separate slices and report into one aggregate. |
| [`/blast-radius`](../../skills/blast-radius/SKILL.md) | Finds what else a small change could break, and proves the one fact it depends on by running code. |

On a hard PR, interrogate runs several rounds. Each round re-runs every surviving finding.

## Clean before review

- [`/deslop`](../../skills/deslop/SKILL.md) removes AI-written code patterns from the diff. Run it before each commit.
- [`/no-comments`](../../skills/no-comments/SKILL.md) runs the Comment Sicko agent to strip comments that restate the code. A comment survives only for a constraint, an external quirk, or an invariant that the code can't show.
- Prose gets a writing skill that ends with [`/unslop`](../../skills/unslop/SKILL.md): `technical-writing` for docs and PR bodies, `write-prose` for replies. [Pick a writing skill](11-writing.md) has the full table.

## Prompts to copy

```text
/ayvbrg-mode implement ticket 02 of shared-credit-pool. delegate the code on the feature row. read the diff and rerun the tests yourself before you accept it.
```

```text
spawn one implementer per independent workstream, each in its own worktree. no two workers share files.
```

```text
/interrogate review this branch. keep only findings a run proves.
```

```text
/blast-radius this change to the usage event format. what else reads it?
```

```text
/arena build two versions of the retry scheduler and compare them on the replay fixture.
```

```text
deslop and run /no-comments on the diff, then unslop the PR body.
```

Next: [Verify and ship](06-verify-and-ship.md).
