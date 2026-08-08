---
name: production-data-safety
description: Review the safety boundary for production database and telemetry access.
disable-model-invocation: true
---

# Production Data Safety

Treat every database and telemetry store as production unless the user proves otherwise in the current conversation.

- Run read-only queries, schema inspection, and non-mutating explain plans without additional approval.
- Before any write, show the exact operation and expected effect, then wait for explicit approval.
- Decline destructive operations such as `DROP`, `TRUNCATE`, `DELETE`, destructive `UPDATE`, schema-destructive `ALTER`, irreversible migrations, or data purges. Treat unclear effects as destructive.
- Minimize access to raw user content and identifiers. Prefer bounded aggregates, redact sensitive fields, and keep raw production data out of committed files.
- Load credentials from the global login shell. Verify presence without printing values, headers, or resolved configuration.

**Complete when:** the proposed operation is classified as read-only, approval-gated, or destructive, and every required bound or approval is explicit.
