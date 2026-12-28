---
name: domain-modeling
description: Build and sharpen a project's domain model. Use when discussing codebase terminology, writing or editing a GLOSSARY.md, or recording or editing an ADR.
---

# Domain Modeling

Build and sharpen the project's domain model while you design: challenge terms, invent edge-case scenarios, and write the glossary and decisions down the moment they crystallise. Reading `GLOSSARY.md` for vocabulary needs no skill; this one is for changing the model.

## File structure

Most repos have a single [bounded context](https://martinfowler.com/bliki/BoundedContext.html):

```
/
├── GLOSSARY.md
├── docs/
│   └── adr/
│       ├── 0001-event-sourced-orders.md
│       └── 0002-postgres-for-write-model.md
└── src/
```

A root `GLOSSARY-MAP.md` means multiple contexts; it points to where each lives (format in [GLOSSARY-FORMAT.md](./GLOSSARY-FORMAT.md)):

```
/
├── GLOSSARY-MAP.md
├── docs/
│   └── adr/                          ← system-wide decisions
├── src/
│   ├── ordering/
│   │   ├── GLOSSARY.md
│   │   └── docs/adr/                 ← context-specific decisions
│   └── billing/
│       ├── GLOSSARY.md
│       └── docs/adr/
```

With several contexts, infer which one the topic belongs to, and ask if unclear. Create files lazily: a root `GLOSSARY.md` when the first term is resolved, `docs/adr/` when the first ADR is needed.

## During the session

- **Challenge against the glossary.** When the user's term conflicts with `GLOSSARY.md`, say so at once: "Your glossary defines 'cancellation' as X, but you seem to mean Y. Which is it?"
- **Sharpen fuzzy language.** Propose a precise canonical term for a vague or overloaded one: "You're saying 'account': do you mean the Customer or the User? Those are different things."
- **Qualify generic nouns.** When a generic noun (action, event, status, type) would mean two things in one context, qualify it with the concept that owns it: **Message Action**, not **Action**. Across contexts, leave it bare: the context already qualifies it.
- **Stress-test with scenarios.** Invent concrete edge cases that force the user to be precise about the boundaries between concepts.
- **Cross-reference with code.** When the user states how something works, check the code and surface contradictions: "Your code cancels entire Orders, but you just said partial cancellation is possible. Which is right?"
- **Update `GLOSSARY.md` inline** as each term resolves, per [GLOSSARY-FORMAT.md](./GLOSSARY-FORMAT.md). It is a glossary and nothing else: no implementation details, spec, or scratch notes.
- **Offer ADRs sparingly**, only when all three hold, per [ADR-FORMAT.md](./ADR-FORMAT.md):
  1. **Hard to reverse**: changing your mind later costs something meaningful.
  2. **Surprising without context**: a future reader will wonder "why did they do it this way?"
  3. **The result of a real trade-off**: there were genuine alternatives, and you picked one for specific reasons.
