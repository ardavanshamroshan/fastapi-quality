---
name: fastapi-quality-refactor
description: Restructure a Python or FastAPI workflow while preserving behavior. Use for mixed responsibilities, blocking calls, duplicated decisions and repeated queries.
license: MIT
---

# Refactor one Python workflow

For a plan, show the current responsibility flow, proposed change, contracts and acceptance criteria without modifying anything. For an implementation, work in reversible steps.

1. Pick a concrete pressure such as two conflicting calculations, blocking SDK calls, repeated reads or a route owning a multi-write workflow. Characterize a successful and failing case. Keep bug corrections distinct from structural moves.
2. Use [Python decisions](references/python.md) to choose the owner. Leave a simple typed CRUD route and one local query intact when cohesive. Reuse a domain function, handler or service where it already owns the operation. Keep HTTP-specific dependencies at the framework boundary. Pass resolved values to reusable code.
3. Check [workflow details](references/workflows.md) before moving a transaction, resource, background effect or query. Keep data loading explicit. Compare SQL or outbound calls for one and many items, including serialization. Preserve ordering, pagination and output.
4. In edit mode, change the smallest coherent slice. Verify public imports, request examples, rejection behavior and effects using the existing toolchain. Show why the chosen structure reduces maintenance cost. If ownership is already clear, leave it alone.

## FastAPI and Python quality rules

Understand the current design, preserve required behavior, solve the demonstrated problem in the simplest suitable place and verify the result. Stop when the evidence supports keeping the code as it is.

### Scope and execution

- Follow project instructions and the user's scope. Review, audit, coaching, verification plans and requests for advice are read-only. A report-only request overrides any edit workflow. Return the report in chat. For source-only work read files and local history without importing the app, collecting tests, starting tools that write caches, accessing services or modifying Git state.
- Locate the affected package, callers, entry points, tests, runtime targets and dependency versions. A monorepo may contain an API, a pure Python library, a CLI, workers and a frontend. Apply only relevant checks. Skip framework recommendations where no FastAPI boundary exists.
- Separate required behavior from today's implementation. Preserve unrelated work. For authorized changes, characterize the current result, isolate intentional behavior changes and review the final diff. No unsolicited dependency changes, deployments or data operations.

### Checks for every affected path

1. **Contracts.** Trace input → validation → permission → operation → stored state and effects → output, noting actual execution order. Use typed FastAPI parameters and validated schemas for structured input. Keep simple scalars simple. Account for missing, null, zero and false. Preserve response fields, errors and public Python signatures.
2. **Ownership.** Keep handlers focused. Identify God functions, God classes, hidden I/O and duplicated rules by their consequences. Reuse a fitting owner, standard library or installed facility first. A module function or direct query can be enough. Never impose a repository, service, protocol, folder layout, ORM, queue, version prefix or async conversion by default.
3. **Runtime.** Trace blocking calls into helpers, dependencies and serializers. Keep the event loop responsive. Bound concurrency, timeouts, memory and retries. Preserve cancellation, cleanup, transactions and retry safety. Check for per-item database or network calls. Distinguish observed counts from predicted growth.
4. **Protection.** Preserve the documented actor, tenant, record and field rules independently of input validation. Use parameterized values, scoped resources and explicit output contracts. Keep secrets and private data out of examples, logs, debug tools and reports.
5. **Python behavior.** Respect truthiness, iteration order, iterator consumption, mutable defaults, exception causes, type contracts and import side effects. Confirm exports, registrations, plugins, dynamic callers and optional dependencies before removing anything.
6. **Evidence.** Cite a path and symbol or line, triggering condition, consequence, smallest remedy and a check. Separate defects, team rules, trade-offs and unknowns. Only suggest optional changes for a remaining concrete cost. Say when no change is warranted.
7. **Verification.** For authorized execution first verify test isolation, including import-time hooks, lifespan, fixtures, databases, queues, network clients and external effects. Use disposable resources and fakes. Cover success, failure, relevant denial and cleanup. State what ran, what passed and what remains unverified. Never present proposed tests as results.
