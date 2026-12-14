---
disable-model-invocation: true
name: access-production-data
description: Query databases and telemetry, inspect live schemas, or change production data, dashboards, flags, and migrations through the available backend tools.
---

# Access production data

Resolve the target from the environment and task, reading configuration or live metadata to tell development, staging, and production apart. Apply [Never Block on the Human](../principle-never-block-on-the-human/SKILL.md) to consequential actions; this skill adds no approval ladder.

1. Resolve the database, environment, operation, and expected effect. Reads proceed. A production mutation proceeds when the request covers its target and intended effect, with no second approval round; a request to fix application code is not a request for a live data repair. Before a destructive production operation, establish the exact affected objects or rows and confirm the user's existing instruction covers that action; resolve missing scope first while continuing independent work.
2. Read only the relevant backend recipe. For another store, inspect its live tooling; a read-only tool stays read-only, so mutate only through a supported write tool.

   | Backend | Server | Recipe |
   | --- | --- | --- |
   | Databricks Unity Catalog | `databricks` | [Databricks](references/databricks.md) |
   | Metabase analytics | `metabase` | [Metabase](references/metabase.md) |
   | SigNoz telemetry | `signoz` | [SigNoz](references/signoz.md) |

   For a recipe backend, first verify its global server and discover its live tools:

   ```bash
   MCPORTER_CONFIG="${XDG_CONFIG_HOME:-$HOME/.config}/mcporter/mcporter.json"
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" list <server> --status --json --exit-code
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" list <server> --brief
   ```

   **Complete when:** status is `ok`, tools are returned, and `source.kind` is `local` with the global configuration path.
3. Inspect the live tool schema. Start with bounded aggregates over relevant time windows. Before a mutation, inspect the target state, choose the smallest operation that achieves the request, and establish how to verify or recover it. Exercise migrations in development when available, and verify both states of a changed flag. Missing credentials or enforced permissions are tool blockers: report them without inventing an access path.
4. Verify the returned object or resulting state. Report the target, operation, bounds, result, and evidence. Redact sensitive fields and keep raw production data out of committed files and replies.

Finish when the requested result is verified, or name the exact blocked operation and the work that remains.
