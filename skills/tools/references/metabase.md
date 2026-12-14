# Metabase recipe

Inspect production analytics through the global `metabase` server, after the server check in [tools](../SKILL.md#server-check).

1. Locate the target database, dashboard, card, collection, or table with the smallest discovery call, and fetch saved-content details before execution.

   **Complete when:** the exact saved-content and database IDs and parameters are known.
2. Execute saved questions with the live `execute_card` schema. For native analysis SQL, inspect `execute_query`, select the database ID, discover schema, and issue a bounded query:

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
3. For a requested content change, inspect the live mutation schema, apply the scoped operation, and fetch the changed object.

   **Complete when:** the report states saved-content and database IDs, query window, parameters, filters, aggregation, row limit, result, and direct verification.

On startup or authentication failure, confirm `npx` and `METABASE_TOKEN` are available without printing the token. Reinspect schemas when tool arguments differ from memory.
