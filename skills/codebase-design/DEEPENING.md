# Deepening

Deepen a cluster of shallow modules according to its dependencies. Use the [Codebase design vocabulary](SKILL.md#glossary).

## Dependency categories

When assessing a candidate for deepening, classify its dependencies. The category determines how the deepened module is tested across its seam.

### 1. In-process

Pure computation, in-memory state, no I/O. Always deepenable: merge the modules and test through the new interface directly. No adapter needed.

### 2. Local-substitutable

Dependencies with local test stand-ins, such as PGLite for Postgres or an in-memory filesystem. Deepen the module if the stand-in exists. Test the module with that stand-in running in the test suite. Keep the seam internal, with no port at the module's external interface.

### 3. Remote but owned (Ports & Adapters)

Your own services across a network boundary, such as microservices or internal APIs. Define a port, an interface, at the seam. The deep module owns the logic. Inject the transport as an adapter. Tests use an in-memory adapter. Production uses an HTTP, gRPC, or queue adapter.

Example recommendation: "Define a port at the seam, with an HTTP adapter for production and an in-memory adapter for tests. The logic stays in one deep module even though it is deployed across a network."

### 4. True external (Mock)

Third-party services you do not control, such as Stripe or Twilio. The deepened module takes the external dependency as an injected port. Tests provide a mock adapter.

## Seam discipline

- **One adapter means a hypothetical seam. Two adapters means a real one.** Introduce a port only when at least two adapters are justified, typically for production and tests. A single-adapter seam adds indirection.
- **Internal seams vs external seams.** A deep module can have internal seams, private to its implementation and used by its own tests, as well as the external seam at its interface. Keep internal seams private even when tests use them.

## Testing strategy: replace, don't layer

- Before deleting old tests on the shallow modules, ensure replacement tests at the deepened module's interface cover the behavior that must remain. Remove tests that only check obsolete implementation details.
- Write new tests at the deepened module's interface. The **interface is the test surface**.
- Tests assert on observable outcomes through the interface, not internal state.
- Tests should survive internal refactors, since they describe behaviour, not implementation. If a test has to change when the implementation changes, it's testing past the interface.
