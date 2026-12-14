---
name: codebase-design
description: Design deep modules with a shared vocabulary. Use when the user wants to design or improve a module's interface, find deepening opportunities, decide where a seam goes, or make code more testable or AI-navigable, or when another skill needs the deep-module vocabulary.
---

# Codebase Design

Design **deep modules**: a lot of behaviour behind a small interface, placed at a clean seam, testable through that interface. Depth buys leverage for callers and locality for maintainers.

## Glossary

Use these terms exactly; consistent language is the point.

**Module**: anything with an interface and an implementation, at any scale: a function, class, package, or tier-spanning slice. It has exactly one interface. _Avoid_: unit, component, service.

**Interface**: everything a caller must know to use the module correctly: the type signature, plus invariants, ordering constraints, error modes, required configuration, and performance characteristics. _Avoid_: API, signature, the TypeScript `interface` keyword, a class's public methods (all too narrow).

**Implementation**: the module's body of code. Distinct from **adapter**: a Postgres repo is a small adapter with a large implementation, an in-memory fake the reverse. Say "adapter" when the seam is the topic, "implementation" otherwise.

**Depth**: leverage at the interface, the behaviour a caller or test can exercise per unit of interface they must learn. **Deep** means much behaviour behind a small interface; **shallow** means an interface nearly as complex as the implementation. Measure depth as leverage, never as the ratio of implementation lines to interface lines (Ousterhout), which rewards padding.

**Seam** _(Michael Feathers)_: a place where you can alter behaviour without editing in that place; the location where a module's interface lives. Where the seam goes is its own decision, apart from what goes behind it. _Avoid_: boundary (overloaded with DDD's bounded context).

**Adapter**: a concrete thing that satisfies an interface at a seam. It names a role (the slot it fills), not substance.

**Leverage**: what callers get from depth: more capability per unit of interface learned. One implementation pays back across N call sites and M tests.

**Locality**: what maintainers get from depth: change, bugs, knowledge, and verification concentrate in one place. Fix once, fixed everywhere.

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

## Principles

- **Depth is a property of the interface, not the implementation.** A deep module can be built from small, mockable, swappable parts that stay out of its interface. It can have **internal seams**, private to its implementation and used by its own tests, beside the **external seam** at its interface. Keep internal seams out of the interface even when tests use them.
- **The deletion test.** Imagine deleting the module. If complexity vanishes, it was a pass-through. If complexity reappears across N callers, it was earning its keep.
- **The interface is the test surface.** Callers and tests cross the same seam. Wanting to test _past_ the interface means the module is probably the wrong shape.
- **One adapter means a hypothetical seam. Two adapters mean a real one.** Add a port only when something actually varies across it, typically production plus test.

## Designing for testability

Shrink the interface: fewer methods mean fewer tests, simpler parameters mean simpler setup, and more complexity hides inside.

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

## Going deeper

- **Deepening a cluster given its dependencies:** [DEEPENING.md](DEEPENING.md) covers dependency categories and replace-don't-layer testing.
- **Exploring alternative interfaces:** [DESIGN-IT-TWICE.md](DESIGN-IT-TWICE.md) runs parallel sub-agents to design the interface several radically different ways, then compares them on depth, locality, and seam placement.
