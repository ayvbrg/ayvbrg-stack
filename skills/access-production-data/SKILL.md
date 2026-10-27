---
disable-model-invocation: true
name: access-production-data
description: Query databases and telemetry, inspect live schemas, or change production data, dashboards, flags, and migrations through the available backend tools.
---

# Access production data

Use the environment and task to resolve the target. Read configuration or live metadata to distinguish development, staging, and production. Apply [Never Block on the Human](../principle-never-block-on-the-human/SKILL.md) to consequential actions; this skill adds no approval ladder.

1. Resolve the database, environment, operation, and expected effect. Reads proceed. Production mutations proceed when the request covers the production target and intended effect; a request to fix application code does not by itself request a live data repair. Reuse that scope without a second approval round. For a destructive production operation, establish the exact affected objects or rows and use the user's existing instruction when it covers that action. Resolve missing scope before that operation while continuing independent work.
2. Read only the relevant backend recipe.

   | Backend | Recipe |
   | --- | --- |
   | Databricks Unity Catalog | [Databricks](references/databricks.md) |
   | Metabase analytics | [Metabase](references/metabase.md) |
   | SigNoz telemetry | [SigNoz](references/signoz.md) |

   For another store, inspect its live tooling. A read-only tool remains read-only; use an available supported write tool for requested mutations.
3. Inspect the live tool schema. Start with bounded aggregates and relevant time windows. Before a mutation, inspect the target state, choose the smallest operation that achieves the request, and establish how to verify or recover it. Exercise migrations in development when available and verify both states of a changed flag. Missing credentials or enforced permissions are concrete tool blockers; report them without inventing an access path.
4. Verify the returned object or resulting state. Report the target, operation, bounds, result, and evidence. Redact sensitive fields and keep raw production data out of committed files and replies.

Finish when the requested result is verified, or identify the exact blocked operation and the work that remains.
