# SigNoz recipe

Use the global `signoz` server to analyze production logs and traces.

1. Verify the global server and discover its live tools:

   ```bash
   MCPORTER_CONFIG="${XDG_CONFIG_HOME:-$HOME/.config}/mcporter/mcporter.json"
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" list signoz --status --json --exit-code
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" list signoz --brief
   ```

   **Complete when:** status is `ok`, tools are returned, and `source.kind` is `local` with the global configuration path.
2. Inspect the exact schema before first use of a tool:

   ```bash
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" list signoz.signoz_aggregate_logs \
     --schema --all-parameters
   ```

   **Complete when:** the selected tool's current input schema and result shape are known.
3. Start with a 15-minute aggregate and `limit=20`. Expand the window or retrieve raw records only when the aggregate supports the next probe. Correlate by service, environment, operation, trace ID, alert ID, and an explicit time window.

   Keep raw log or trace retrieval at 100 rows or fewer per probe. Retrieve message bodies and span attributes only when required. Bound `start`, `end`, `limit`, and `offset` for builder queries.

   **Complete when:** each probe has an explicit time range, filters, and row limit.
4. For an approved dashboard change, inspect the live mutation schema, apply the exact approved operation, and verify the returned dashboard.

   **Complete when:** every reported claim identifies the tool, bounded time range, filters, relevant identifiers, result, and direct verification.

On 401 or 403, confirm `SIGNOZ_MCP_AUTH` exists in the login shell without printing it. For timeouts or large responses, shrink the window and limit.
