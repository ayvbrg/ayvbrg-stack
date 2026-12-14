# SigNoz recipe

Analyze production logs and traces through the global `signoz` server, after the server check in [tools](../SKILL.md#server-check).

1. Inspect the exact schema before first use of a tool:

   ```bash
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" list signoz.signoz_aggregate_logs \
     --schema --all-parameters
   ```

   **Complete when:** the selected tool's current input schema and result shape are known.
2. Start with a 15-minute aggregate and `limit=20`. Widen the window or retrieve raw records only when the aggregate supports the next probe. Correlate by service, environment, operation, trace ID, alert ID, and an explicit time window. Keep raw log or trace retrieval at 100 rows or fewer per probe, retrieve message bodies and span attributes only when required, and bound `start`, `end`, `limit`, and `offset` for builder queries.

   **Complete when:** each probe has an explicit time range, filters, and row limit.
3. For a requested dashboard change, inspect the live mutation schema, apply the scoped operation, and verify the returned dashboard.

   **Complete when:** every reported claim identifies the tool, bounded time range, filters, relevant identifiers, result, and direct verification.

On 401 or 403, confirm `SIGNOZ_MCP_AUTH` exists in the login shell without printing it. On timeouts or large responses, shrink the window and limit.
