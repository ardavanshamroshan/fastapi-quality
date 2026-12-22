# Trace the affected workflow

Use only relevant rows. For source-only work propose the evidence in the last column. Label any unexecuted check as pending.

## HTTP, dependencies and data

| Trigger | Decision | Smallest useful check |
|---|---|---|
| Handler signature or registration changed | Trace application factory, mounted router order, prefix, method, path parameters, dependencies, aliases, status, headers and OpenAPI operation ID. Preserve CLI or SDK consumers. | Compare a real request and response example and the affected OpenAPI fragment. Check static versus dynamic paths. |
| Complex input or partial update | Keep pure shape validation at the boundary. Resolve database-backed checks through the existing operation or dependency. Check coercion, nested extra keys and fields actually supplied. | Contrast absent, null, zero, false and an invalid value. Assert persisted fields and error location. |
| Reused dependency | Track dependencies of dependencies, request caching, overrides and cleanup order. A dependency can perform mandatory work even if its result is unused. | Verify execution count where relevant and exercise success, rejection and teardown. A validation error alone proves no permission decision. |
| API output changes | Compare the declared return type or response model with the actual response. Direct Response objects, streams and WebSockets need their own contracts. Avoid assuming a fixed number of serialization passes. | Assert exact public fields, aliases, decimals, timezone offsets, omitted values, media types and errors. |
| List or search | Bound size and set a stable order with a unique tie-breaker. Preserve tenant and filter scope in count and data queries. Match existing offset or cursor semantics. | Seed equal sort keys. Compare first, next, empty and last pages. Check duplicates, gaps, totals and continuation after a change. |
| Relationship, property or computed field | Trace lazy attributes through DTO conversion, Pydantic serializers and template loops. With SQLAlchemy consider projections, select-in loading or joins based on actual cardinality. A join may multiply rows. | Compare one and many parents through final serialization. Record query shapes and row counts. Do not assume every N+1 fix yields one query. |
| Multi-step write or concurrency | Identify the transaction owner. Keep commit failure visible before promising success. Enforce invariants atomically with the existing database. Avoid irreversible external effects during transaction retries. | Force a failure after a partial write in a disposable database. Verify rollback and distinct retry versus competing write behavior on the relevant engine. |
| Alembic or schema change | Preserve applied history. Inspect generated steps, foreign keys, server defaults, naming, backfill, locking and compatibility with old readers. | Verify populated and empty fixtures. Specify tested downgrade or a forward recovery when reversal loses data. |

## Execution and resources

| Trigger | Decision | Smallest useful check |
|---|---|---|
| Slow async route | Follow all calls. FastAPI dispatches ordinary sync routes and dependencies to a thread pool. A sync helper called directly in an async handler runs there on the loop. Prefer existing async I/O, a compatible sync path or bounded offloading for thread-safe blocking I/O. | Check a concurrent cheap request and worker saturation under isolated load. A synchronous signature alone is no defect. |
| Heavy computation or fan-out | Distinguish pure Python CPU work, native code and waiting. Bound task count, memory and cancellation. Consider processes or existing workers if measurement warrants it. | Compare representative input and cancellation. Check that unfinished tasks release resources. |
| Session, connection or client | Track pool ownership across worker processes and event loops. Use app lifespan for shared clients when suitable. Keep mutable sessions scoped to one unit of work. Never use one SQLAlchemy AsyncSession concurrently across tasks. | Trace startup, partial startup failure, exception, request end and shutdown. Check connection return under concurrent work. |
| Yield dependency or stream | Verify installed FastAPI cleanup timing and which context owns the iterator. Keep required resources alive through the last read and close on disconnect. Avoid holding an unrelated transaction open during a stream. | Test first and last chunk, cancellation, error and cleanup. Avoid inferring timing from buffered responses. |
| Background task or event | In-process BackgroundTasks can be lost. Decide from required delivery, scheduling and retry semantics. Pass stable identifiers to deferred work and acquire fresh resources. | Simulate worker failure and duplicate delivery. Distinguish enqueue from handler completion. Reconcile unknown write outcomes before retry. |
| External I/O or cache | Bound connection, read and overall deadlines including retries. Budget per-worker pools. Cache only after defining freshness, key scope, invalidation and private-data separation. | Fake the actual client and check request count, timeout, rollback, expiry and another valid scope. |
| CLI, WebSocket or event consumer | Preserve exit status and stdout versus stderr, connection lifetime, ordering, backpressure, disconnect handling and error frames as applicable. | Check a clean run, partial output or disconnect and cleanup. Do not apply JSON response conventions to every transport. |
| Deployment or health | Separate liveness from readiness. Verify worker count against actual memory, CPU and total pool budgets. Trace configuration precedence, structured redacted logs and graceful shutdown. | Check the intended runtime and relevant health responses in isolation. Never infer a deployment from a local test. |

## Test selection

Prefer existing pytest or unittest fixtures. Use a pure unit test for a rule, a route test for validation and output, and an integration test for transaction behavior. Use a context-managed TestClient for sync scenarios when compatible. For async resources use the project's ASGI client on the right loop. HTTPX ASGITransport alone does not run lifespan. Restore only changed dependency overrides, including prior values, even after failure. Avoid replacing the policy being tested. Never assume importing an app or collecting tests is harmless.
