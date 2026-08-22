# The map

Seed for the repo's root `AGENTS.md`, with `CLAUDE.md` symlinked to it. Keep the
sections this repo has something to point at and delete the rest. Every line is a
pointer; a rule written here instead of in its working agreement is the failure
this shape exists to prevent.

```markdown
# <Repo name>

Use this file as a map, not a manual. It is the table of contents for this
repository's knowledge base. Code and tests define current behavior; `docs/`
records vocabulary, architecture, decisions, working agreements, and evidence.
Start here, then read only the sources relevant to your task.

**Keep the maps current.** Whenever you add, move, rename, or remove a source of
truth under `docs/`, update its pointer here in the same change. A stale map is a
broken map.

## Orientation

- [Domain vocabulary](CONTEXT.md) defines this repo's ubiquitous language. Read
  it before naming domain concepts.
- [Architecture decisions](docs/adr/) records durable decisions and their
  constraints.
- <one line per further source of truth: coding standards, architecture
  overview, artifact storage>

## Working agreements (`docs/agents/`)

- [Issue workflow](docs/agents/issue-tracker.md) records where issues live and
  the CLI conventions for reading and writing them.
- [Triage labels](docs/agents/triage-labels.md) defines the canonical label vocabulary.
- [Domain documentation rules](docs/agents/domain.md) explains how to use
  `CONTEXT.md` and the ADRs without inventing vocabulary or overriding a decision.
- [Delegate model routing](docs/agents/models.md) names each workflow route and
  its scalar, panel, or pool value per runtime. Read it before spawning a delegate.

## Implementation and verification

- <the command that runs the tests, the task file, the local development doc>
- <one line per global skill this repo relies on, naming what it owns here>

## Research

Durable findings from outside this repo live in the shared vault at
`~/.research`. Use the global `research` skill to investigate a question, query
what is already known, or re-check a finding against a moved upstream. Link a
vault page rather than adding a `docs/research/` directory here.

## Secrets

Keep secrets local. Credentials, tokens, account data, and `.env` values stay out
of code, documentation, issues, plans, research, and prototypes.
```

## Writing it

**Orientation** names the sources a reader consults before changing anything.
**Working agreements** names one file per topic under `docs/agents/`, each
written from this skill's templates.

A monorepo adds a section per package or repository, each pointing at that
directory's own scoped `AGENTS.md`, and says to read the affected one before
editing it.

Each pointer states what the material is and the condition for reaching it. "Read
before naming domain concepts" fires; "domain information" does not.
