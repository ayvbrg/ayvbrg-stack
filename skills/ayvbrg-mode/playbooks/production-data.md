### Production data

**Every database, telemetry store, and flag is production until proven otherwise in this conversation.** Covers a query you need an answer from, a migration, a flag flip, and a secret rotation.

1. Read the **production-data-safety** skill and classify the operation before the first command. It owns the classes, the approval bar, and the decline list. Treat an unclear effect as destructive.
2. Read-only queries, schema inspection, and non-mutating explain plans proceed without asking. The **databricks-mcp-analysis**, **metabase-mcp-analysis**, and **signoz-mcp-analysis** skills own their respective stores.
3. Bound the query before running it. A limit, a time window, and an aggregate rather than raw rows. Minimize access to raw user content and identifiers, redact sensitive fields, and keep production data out of committed files and out of the reply.
4. Load credentials from the global login shell. Verify a key is present without printing its value, its header, or the resolved configuration.
5. For any write, show the exact operation and its expected effect, then wait for explicit approval. Include the row count it will touch, measured with a read-only query first.
6. Decline anything on the skill's destructive list, and treat an operation you cannot classify as being on it.
7. Run a migration against the development environment first and verify there, per **principle-prove-it-works**. Migrations rerun after crashes and partial applies, so they converge to the same end state, per **principle-make-operations-idempotent**.
8. A production migration runs after its pull request merges, not before, and only on an explicit request.
9. Verify a flag change on the real surface with the flag both on and off. The off path is what everyone else sees.
10. Say what you observed rather than what you expected. A query that returned nothing is a result.

**Reply:** the classification, the exact operation, the bounded result, what you verified and where, and the approval you got for anything that wrote.
