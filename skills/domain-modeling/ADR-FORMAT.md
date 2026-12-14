# ADR Format

ADRs live in `docs/adr/` as `0001-slug.md`, `0002-slug.md`, and so on. Number a new one by incrementing the highest number there.

## Template

```md
# {Short title of the decision}

{1-3 sentences: what's the context, what did we decide, and why.}
```

A single paragraph is enough; the value is recording _that_ a decision was made and _why_. Add a section only when it earns its place:

- **Considered Options**: when the rejected alternatives are worth remembering.
- **Consequences**: when non-obvious downstream effects need calling out.

## When a decision changes

The code stays the source of truth for _what_ the app does; an ADR adds _why_. When the code moves on from an ADR, write a new ADR for the new decision, list the old approach in its Considered Options ("we did this, and dropped it, because..."), and delete the old ADR; git keeps it. Also delete any ADR that fails the three-part bar in [SKILL.md](SKILL.md).

## What qualifies

- **Architectural shape.** "We're using a monorepo." "The write model is event-sourced, the read model is projected into Postgres."
- **Integration patterns between contexts.** "Ordering and Billing communicate via domain events, not synchronous HTTP."
- **Technology choices that carry lock-in**: database, message bus, auth provider, deployment target. Only the ones that would take a quarter to swap out.
- **Boundary and scope decisions.** "Customer data is owned by the Customer context; other contexts reference it by ID only." The explicit no-s are as valuable as the yes-s.
- **Deliberate deviations from the obvious path.** "We're using manual SQL instead of an ORM because X." Anything a reasonable reader would assume the opposite of, so the next engineer doesn't "fix" it.
- **Constraints not visible in the code.** "We can't use AWS because of compliance requirements." "Response times must be under 200ms because of the partner API contract."
- **Non-obvious rejected alternatives.** If you picked REST over GraphQL for subtle reasons, record it, or someone will suggest GraphQL again in six months.
