# GLOSSARY.md Format

## Structure

```md
# {Context Name}

{One or two sentence description of what this context is and why it exists.}

## Language

**Order**:
{A one or two sentence description of the term}
_Avoid_: Purchase, transaction

**Invoice**:
A request for payment for an **Order**, sent to its **Customer** after delivery.
_Avoid_: Bill, payment request

**Customer**:
A person or organization that places an **Order**.
_Avoid_: Client, buyer, account
```

## Rules

- **Be opinionated.** Of several words for one concept, pick the best and list the others under `_Avoid_`.
- **Keep definitions tight**: one or two sentences defining what the term IS, not what it does.
- **Bold other glossary terms inside a definition** (`**Order**`), and let the sentence say how the two relate.
- **Only terms specific to this context.** General programming concepts (timeouts, error types, utility patterns) stay out, however much the project uses them.
- **Group terms under subheadings** when natural clusters emerge; a single cohesive area stays a flat list.

## Multiple contexts

A `GLOSSARY-MAP.md` at the repo root lists the contexts, where they live, and how they relate:

```md
# Glossary Map

## Contexts

- [Ordering](./src/ordering/GLOSSARY.md): receives and tracks customer orders
- [Billing](./src/billing/GLOSSARY.md): generates invoices and processes payments
- [Fulfillment](./src/fulfillment/GLOSSARY.md): manages warehouse picking and shipping

## Relationships

- **Ordering → Fulfillment**: Ordering emits `OrderPlaced` events; Fulfillment consumes them to start picking
- **Fulfillment → Billing**: Fulfillment emits `ShipmentDispatched` events; Billing consumes them to generate invoices
- **Ordering ↔ Billing**: Shared types for `CustomerId` and `Money`
```
