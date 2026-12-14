# Deepening

How to deepen a cluster of shallow modules safely, given its dependencies. Uses the vocabulary and seam principles in [SKILL.md](SKILL.md).

## Dependency categories

Classify each candidate's dependencies. The category decides how the deepened module is tested across its seam.

1. **In-process**: pure computation, in-memory state, no I/O. Always deepenable: merge the modules and test through the new interface. No adapter.
2. **Local-substitutable**: dependencies with local test stand-ins (PGLite for Postgres, an in-memory filesystem). Deepenable when the stand-in exists; the test suite runs it. The seam stays internal, with no port at the external interface.
3. **Remote but owned (ports & adapters)**: your own services across a network (microservices, internal APIs). Define a **port** at the seam; the deep module owns the logic and the transport is injected as an **adapter**: in-memory in tests, HTTP/gRPC/queue in production. Recommendation shape: _"Define a port at the seam, implement an HTTP adapter for production and an in-memory adapter for testing, so the logic sits in one deep module even though it's deployed across a network."_
4. **True external (mock)**: third-party services you don't control (Stripe, Twilio). The deepened module takes the dependency as an injected port; tests provide a mock adapter.

## Testing: replace, don't layer

- Write new tests at the deepened module's interface, asserting observable outcomes, never internal state.
- Delete the old unit tests on the shallow modules once those exist.
- A test that must change when only the implementation changes is testing past the interface.
