---
name: principle-migrate-callers-then-delete-legacy-apis
description: "Use when an internal API replacement permits a coordinated caller migration."
---

# Migrate callers then delete legacy APIs

When an internal API is replaced, migrate its callers and remove the old path in the same refactor. Use this when external consumers do not require compatibility and the project permits coordinated changes.

1. Inventory callers, tests, types, documentation, and examples.
2. Migrate every affected consumer to the new contract.
3. Delete the retired API and tests that protect only its implementation.
4. Verify the new contract and search for remaining active references to the old path.

Keep a compatibility adapter only for a real external consumer. Give it an owner and removal condition. Existing internal callers are migration work, not a reason to preserve two APIs.
