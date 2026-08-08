---
name: signoz-mcp-analysis
description: Analyze production SigNoz telemetry through mcporter.
disable-model-invocation: true
---

# SigNoz MCP Analysis

Read [`../production-data-safety/SKILL.md`](../production-data-safety/SKILL.md), then use the global `signoz` server through direct `mcporter` calls.

## Steps

1. Verify the global server and discover its live inventory:

   ```bash
   MCPORTER_CONFIG="${XDG_CONFIG_HOME:-$HOME/.config}/mcporter/mcporter.json"
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" list signoz --status --json --exit-code
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" list signoz --brief
   ```

   Continue when status is `ok`, tools are returned, and `source.kind` is `local` with the global config path.
2. Inspect the exact schema before first use of a tool:

   ```bash
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" list signoz.signoz_aggregate_logs \
     --schema --all-parameters
   ```

3. Start with a 15-minute aggregate and `limit=20`. Expand the window or retrieve raw records only when the aggregate supports the next probe. Correlate by service, environment, operation, trace ID, alert ID, and an explicit time window.
4. For requested dashboard changes, inspect the live mutation schema, apply only the requested change after the safety boundary is satisfied, and verify the returned dashboard.

**Complete when:** every reported claim identifies the tool, bounded time range, filters, and relevant identifiers that produced it.

## Bounds

- Keep raw log or trace retrieval at 100 rows or fewer per probe.
- Prefer aggregates before log searches, trace details, or span hierarchies.
- Retrieve message bodies and span attributes only when required.
- Bound `start`, `end`, `limit`, and `offset` for builder queries.

On 401 or 403, confirm `SIGNOZ_MCP_AUTH` exists in the login shell without printing it and stop repeated retries. For timeouts or large responses, shrink the window and limit.
