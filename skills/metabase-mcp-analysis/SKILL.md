---
name: metabase-mcp-analysis
description: Inspect production Metabase analytics through mcporter.
disable-model-invocation: true
---

# Metabase MCP Analysis

Read [`../production-data-safety/SKILL.md`](../production-data-safety/SKILL.md), then use the global `metabase` server through direct `mcporter` calls.

## Steps

1. Verify the global server and discover its current tool schemas:

   ```bash
   MCPORTER_CONFIG="${XDG_CONFIG_HOME:-$HOME/.config}/mcporter/mcporter.json"
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" list metabase --status --json --exit-code
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" list metabase --brief
   ```

   Continue when status is `ok` and `source.kind` is `local` with the global config path.
2. Use the smallest discovery call that locates the target database, dashboard, card, collection, or table. Fetch saved-content details before execution so the report can name exact IDs and parameters.
3. Execute saved questions with the live `execute_card` schema. For native analysis SQL, inspect `execute_query` first, select the database ID, discover schema, and issue a bounded query:

   ```bash
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" list metabase.execute_query \
     --schema --all-parameters
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" call metabase.execute_query \
     --args '{"database_id":2,"query":"SELECT 1 AS connected"}' \
     --output json
   ```

4. For requested Metabase content changes, inspect the live mutation schema, apply only the requested change after the safety boundary is satisfied, and fetch the changed object to verify it.

**Complete when:** the report states saved-content and database IDs, query window, parameters, filters, aggregation, row limit, and result, with observed facts separated from inference.

On startup or authentication failure, confirm `npx` and `METABASE_TOKEN` are available without printing the token. Reinspect schemas when tool arguments differ from memory.
