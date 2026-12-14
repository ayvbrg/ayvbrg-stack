# Databricks recipe

Analyze production data in Unity Catalog through the global `databricks` server, after the server check in [tools](../SKILL.md#server-check). Read repository-specific schema or reconciliation notes when the current project provides them.

1. Inspect the current schema for `databricks.execute_sql_read_only`:

   ```bash
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" list databricks.execute_sql_read_only \
     --schema --all-parameters
   ```

   **Complete when:** the current input schema and result shape are known.
2. Use fully qualified `catalog.schema.table` names. Discover structure with `SHOW`, `DESCRIBE`, or small `SELECT` queries, bound exploratory results with `LIMIT`, and prefer aggregates.

   ```bash
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" call databricks.execute_sql_read_only \
     --args '{"query":"SELECT 1 AS connected"}' --output json
   ```

   **Complete when:** the query has an explicit row limit or aggregate and names every catalog, schema, and table it reads.
3. When a call returns a statement ID, inspect the live poll schema and poll until terminal status.

   **Complete when:** the result is terminal and the report states the query window, filters, joins, aggregation, row limit, and result.

On 401 or authentication failure, confirm `DATABRICKS_MCP_AUTH` exists in the login shell without printing it. On SQL errors, inspect the table and use DBSQL syntax rather than guessing columns.
