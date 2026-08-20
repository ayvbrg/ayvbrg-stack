# Metabase recipe

Use the global `metabase` server to inspect production analytics.

1. Verify the global server and discover its live tools:

   ```bash
   MCPORTER_CONFIG="${XDG_CONFIG_HOME:-$HOME/.config}/mcporter/mcporter.json"
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" list metabase --status --json --exit-code
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" list metabase --brief
   ```

   **Complete when:** status is `ok`, tools are returned, and `source.kind` is `local` with the global configuration path.
2. Use the smallest discovery call that locates the target database, dashboard, card, collection, or table. Fetch saved-content details before execution.

   **Complete when:** the exact saved-content and database IDs and parameters are known.
3. Execute saved questions with the live `execute_card` schema. For native analysis SQL, inspect `execute_query`, select the database ID, discover schema, and issue a bounded query:

   ```bash
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" list metabase.execute_query \
     --schema --all-parameters
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" call metabase.execute_query \
     --args '{"database_id":2,"query":"SELECT 1 AS connected"}' \
     --output json
   ```

   **Complete when:** the query has explicit parameters, filters, aggregation, and row limits.
4. For an approved content change, inspect the live mutation schema, apply the exact approved operation, and fetch the changed object.

   **Complete when:** the report states saved-content and database IDs, query window, parameters, filters, aggregation, row limit, result, and direct verification.

On startup or authentication failure, confirm `npx` and `METABASE_TOKEN` are available without printing the token. Reinspect schemas when tool arguments differ from memory.
