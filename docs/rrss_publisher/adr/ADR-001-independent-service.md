# ADR-001 — Publisher is an independent satellite service

**Status:** Accepted for V1.  
**Decision:** Implement the publisher as a separate Python application under `services/rrss_publisher`, in a separate process/deployment, with its own DB, storage, environment, logs and credentials.

**Rationale:** Social APIs, OAuth, processing delays, rate limits and policy review must not enter the media generation critical path. The generator must work unchanged while the publisher is down.

**Rejected:** imports into the generator, a C11C Suite tab, shared database, generation callback to social APIs, or same-process worker.

**Consequences:** duplicate deployment/configuration and a formal VideoReady contract are required. The initial local import is explicit; future integration is a separate project.
