---
name: codebase-design
description: "Use when designing or improving a module's interface, choosing a seam, finding deepening opportunities, making code easier to test or navigate, or when a design or testing workflow needs the shared deep-module vocabulary."
---

# Codebase design

Design deep modules that provide substantial behaviour through a small interface at a clean seam. Test through that interface. Use this vocabulary and these principles when designing or restructuring code. The aim is leverage for callers, locality for maintainers, and testability for everyone.

## Glossary

Use these terms consistently. Do not substitute "component," "service," "API," or "boundary" for the defined terms.

**Module**: anything with an interface and an implementation, at any scale. Examples include a function, class, package, or slice that spans tiers. _Avoid_: unit, component, service.

**Interface**: everything a caller must know to use the module correctly. This includes the type signature, invariants, ordering constraints, error modes, required configuration, and performance characteristics. _Avoid_: API, signature. These terms are too narrow here because they refer only to type-level details.

**Implementation**: the body of code inside a module. A small adapter can have a large implementation, such as a Postgres repository. A large adapter can have a small implementation, such as an in-memory fake. Use "adapter" when discussing the seam and "implementation" otherwise.

**Depth**: leverage at the interface. The amount of behaviour a caller or test can exercise per unit of interface it must learn. A module is **deep** when substantial behaviour sits behind a small interface. It is **shallow** when the interface is nearly as complex as the implementation.

**Seam**, following Michael Feathers: a place where you can alter behaviour without editing that place. It is the location of a module's interface. Choose where to put the seam separately from what goes behind it. _Avoid_: boundary, which is overloaded with DDD's bounded context.

**Adapter**: something concrete that satisfies an interface at a seam. The term describes its role at the seam, not its internal code.

**Leverage**: the capability callers get per unit of interface they learn. One implementation serves N call sites and M tests.

**Locality**: the concentration of change, bugs, knowledge, and verification in one place rather than across callers. A fix in that place benefits every caller.

## Deep vs shallow

**Deep module** = small interface + lots of implementation:

```
┌─────────────────────┐
│   Small Interface   │  ← Few methods, simple params
├─────────────────────┤
│                     │
│  Deep Implementation│  ← Complex logic hidden
│                     │
└─────────────────────┘
```

**Shallow module** = large interface + little implementation (avoid):

```
┌─────────────────────────────────┐
│       Large Interface           │  ← Many methods, complex params
├─────────────────────────────────┤
│  Thin Implementation            │  ← Just passes through
└─────────────────────────────────┘
```

When designing an interface, ask:

- Can I reduce the number of methods?
- Can I simplify the parameters?
- Can I hide more complexity inside?

## Principles

- **Depth is a property of the interface, not the implementation.** A deep module can contain small, mockable, swappable parts that remain outside its interface. A module can have internal seams, private to its implementation and used by its own tests, as well as the external seam at its interface.
- **The deletion test.** Imagine deleting the module. If complexity vanishes, it was a pass-through. If complexity reappears across N callers, it was earning its keep.
- **The interface is the test surface.** Callers and tests cross the same seam. If you want to test *past* the interface, the module is probably the wrong shape.
- **One adapter means a hypothetical seam. Two adapters means a real one.** Don't introduce a seam unless something actually varies across it.

## Designing for testability

Good interfaces make testing natural:

1. **Accept dependencies, don't create them.**

   ```typescript
   // Testable
   function processOrder(order, paymentGateway) {}

   // Hard to test
   function processOrder(order) {
     const gateway = new StripeGateway();
   }
   ```

2. **Return results, don't produce side effects.**

   ```typescript
   // Testable
   function calculateDiscount(cart): Discount {}

   // Hard to test
   function applyDiscount(cart): void {
     cart.total -= discount;
   }
   ```

3. **Small interface.** Fewer methods require fewer tests. Fewer parameters simplify test setup.

## Relationships

- A **Module** has exactly one **Interface** (the surface it presents to callers and tests).
- **Depth** is a property of a **Module**, measured against its **Interface**.
- A **Seam** is where a **Module**'s **Interface** lives.
- An **Adapter** sits at a **Seam** and satisfies the **Interface**.
- **Depth** produces **Leverage** for callers and **Locality** for maintainers.

## Rejected framings

- **Depth as a ratio of implementation lines to interface lines**, attributed to Ousterhout, rewards padding the implementation. Measure depth by leverage instead.
- **"Interface" as the TypeScript `interface` keyword or a class's public methods** is too narrow. The interface includes every fact a caller must know.
- **"Boundary"**: overloaded with DDD's bounded context. Say **seam** or **interface**.

## Going deeper

- To deepen a cluster, use [Deepening](DEEPENING.md) for dependency categories, seam discipline, and the policy to replace old tests with interface tests.
- To explore alternative interfaces, use [Design it twice](DESIGN-IT-TWICE.md). Run parallel subagents for radically different designs, then compare depth, locality, and seam placement.
