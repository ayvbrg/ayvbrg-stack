---
name: principle-test-behavior-not-implementation
description: "Use when a test is being written, changed, or retained."
---

# Test behavior, not implementation

Call the subject through the interface its users exercise. Assert a concrete expected result or observable effect independently of the implementation.

Check that a plausible defect makes the test fail. Replacing the subject with an inert implementation is one useful probe. A test that still passes may be checking its fixture, a mock, or a constant instead of behavior.

Inspect tests that contain only:

- Weak assertions that accept incorrect outputs.
- Mock call counts or absent results without checking the relevant input and effect.
- Expected values computed by the same logic being tested.
- A repeated configuration constant or prompt sentence.
- Assertions about fixture data without executing the subject.

Test the mechanism that reads a constant instead of pinning the constant. For mocks, inspect the payload or resulting state. When absence is the contract, pair it with an input that produces the corresponding presence when useful.

Keep meaningful relationships across tables and compile-time type checks. Use literal expected values where they express the contract; properties and invariants also provide independent behavioral evidence. Remove a test when no assertion can distinguish correct behavior from a relevant defect.
