---
name: databricks-mcp-analysis
description: Analyze production data in Databricks Unity Catalog through mcporter.
disable-model-invocation: true
---

# Databricks MCP Analysis

Read [`../production-data-safety/SKILL.md`](../production-data-safety/SKILL.md), then use the global `databricks` server through direct `mcporter` calls. Read repository-specific schema or reconciliation notes when the current project provides them.

## Steps

1. Verify the global server and discover its live tools:

   ```bash
   MCPORTER_CONFIG="${XDG_CONFIG_HOME:-$HOME/.config}/mcporter/mcporter.json"
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" list databricks --status --json --exit-code
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" list databricks --brief
   ```

   Continue when status is `ok` and `source.kind` is `local` with the global config path.
2. Inspect the current schema for the selected tool, then use the read-only SQL tool:

   ```bash
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" list databricks.execute_sql_read_only \
     --schema --all-parameters
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" call databricks.execute_sql_read_only \
     --args '{"query":"SELECT 1 AS connected"}' --output json
   ```

3. Use fully qualified `catalog.schema.table` names. Discover structure with `SHOW`, `DESCRIBE`, or small `SELECT` queries; bound exploratory results with `LIMIT` and prefer aggregates.
4. If a call returns a statement ID, inspect the live poll schema and poll until terminal status.

**Complete when:** the report states the query window, filters, joins, aggregation, row limit, and result, with observed facts separated from inference.

For 401 or auth status, confirm `DATABRICKS_MCP_AUTH` exists in the login shell without printing it. For SQL errors, inspect the table and use DBSQL syntax rather than guessing columns.
