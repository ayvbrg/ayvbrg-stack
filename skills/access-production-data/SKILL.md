---
name: access-production-data
description: Access production data and telemetry safely, including live queries, changes, flags, migrations, Databricks, Metabase, and SigNoz.
disable-model-invocation: true
---

# Access production data

Treat every database and telemetry store as production unless the user proves otherwise in the current conversation.

## Steps

1. Classify the operation before the first command.
   - Read-only queries, schema inspection, and non-mutating explain plans proceed without approval.
   - A write is approval-gated. Use read-only inspection to resolve the exact operation, expected effect, and affected rows or objects.
   - Decline `DROP`, `TRUNCATE`, `DELETE`, destructive `UPDATE`, schema-destructive `ALTER`, irreversible migrations, data purges, and unclear operations.

   Prefer bounded aggregates. Redact sensitive fields. Keep raw production data out of committed files and replies.

   Stop and report a declined operation without loading a backend recipe.

   **Complete when:** the operation is read-only, approval-gated, or declined and stopped.
2. Choose one backend and read only its recipe.

   | Backend | Recipe |
   | --- | --- |
   | Databricks Unity Catalog | [references/databricks.md](references/databricks.md) |
   | Metabase analytics | [references/metabase.md](references/metabase.md) |
   | SigNoz telemetry | [references/signoz.md](references/signoz.md) |

   For another store, inspect its live tooling and retain this skill's safety rules.

   **Complete when:** one recipe or live tool owns the operation.
3. Inspect the live tool schema. Bound every query, add a time window when relevant, and aggregate before reading raw rows. Immediately before a write, show the resolved operation, effect, and affected rows or objects, then wait for explicit approval. Run migrations against development first. A production migration requires a merged pull request and a separate explicit request. Verify flags both on and off.

   **Complete when:** the operation ran within its bounds or a safety rule stopped it.
4. Verify the returned object, result, dashboard, flag, or migration directly. Report the classification, operation, backend, bounds, result, proof, and approval for every write. Separate observed facts from inference.

   **Complete when:** every reported claim traces to the verified result.
