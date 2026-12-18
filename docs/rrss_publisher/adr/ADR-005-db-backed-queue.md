# ADR-005 — DB-backed durable queue for V1

**Status:** Accepted for V1.  
**Decision:** Use PostgreSQL row leases/outbox and separate workers; SQLite is for single-process local development only. No Redis/Celery by default.

**Rationale:** Durable publication jobs and atomic publication/outbox creation matter more than introducing an additional distributed component at this scale. Provider rate limits are low enough for bounded workers.

**Reopen:** benchmark evidence shows DB polling/lease semantics are insufficient or throughput needs distributed broker.
