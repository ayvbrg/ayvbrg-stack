---
name: access-production-data
description: "Use when querying or changing a production database or telemetry store, inspecting live schemas or analytics, or operating production flags or migrations, including through Databricks, Metabase, or SigNoz."
disable-model-invocation: true
---

# Access production data

Treat every database and telemetry store as production unless the user proves otherwise in the current conversation.

## Steps

1. Classify the operation before the first command.
   - Read-only queries, schema inspection, and non-mutating explain plans proceed without approval.
   - A write requires explicit authorization. Use read-only inspection to resolve the exact operation, expected effect, and affected rows or objects.
   - Decline `DROP`, `TRUNCATE`, `DELETE`, destructive `UPDATE`, schema-destructive `ALTER`, irreversible migrations, data purges, and unclear operations.

   Prefer bounded aggregates. Redact sensitive fields. Keep raw production data out of committed files and replies.

   Stop and report a declined operation without loading a backend recipe.

   **Complete when:** the operation is classified as read-only, a write requiring authorization, or declined and stopped.

2. Choose one backend and read only its recipe.

   | Backend                  | Recipe                                        |
   | ------------------------ | --------------------------------------------- |
   | Databricks Unity Catalog | [Databricks recipe](references/databricks.md) |
   | Metabase analytics       | [Metabase recipe](references/metabase.md)     |
   | SigNoz telemetry         | [SigNoz recipe](references/signoz.md)         |

   For another store, inspect its live tooling and retain this skill's safety rules.

   **Complete when:** one recipe or live tool owns the operation.

3. Inspect the live tool schema. Bound every query, add a time window when relevant, and aggregate before reading raw rows.

   Before a permitted write, show the resolved target, operation, expected effect, and affected rows or objects. Follow [Authorization](../../rules/authorization.md). Reuse explicit authorization when it covers that target, action, scope, and expected effect. Proceed without another confirmation when they match. If authorization is missing or the resolved operation exceeds it, obtain explicit approval for the uncovered target, action, or scope before writing. The destructive-operation prohibitions in step 1 still apply.

   Run migrations against development first. A production migration requires a merged pull request and a separate explicit request. Verify flags both on and off.

   **Complete when:** the operation ran within its bounds or a safety rule stopped it.

4. Verify the returned object, result, dashboard, flag, or migration directly. Report the classification, operation, backend, bounds, result, and proof. For every write, identify the explicit authorization used. Separate observed facts from inference.

   **Complete when:** every reported claim traces to the verified result.
