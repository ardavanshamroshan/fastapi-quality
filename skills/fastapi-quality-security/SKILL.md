---
name: fastapi-quality-security
description: Implement or verify a specified FastAPI or Python defensive requirement such as a documented permission rule, data minimization or an approved maintenance fix.
license: MIT
---

# Implement a defined FastAPI protection

Use a documented security or privacy requirement, approved maintenance fix or supplied access matrix. Stay within that control. Verification and planning are read-only. Use [control examples](references/controls.md) where relevant.

1. State the actor, operation, scope, allowed data and expected outcome. Use existing policy and product tests. If a required permission decision is missing, surface that decision without inventing a policy.
2. Trace how the approved rule is enforced across the specified entry points. Preserve existing identity providers and authorization owners. Keep the boundary explicit for HTTP, background work and library callers.
3. For implementation, add a regression case for the agreed behavior. Make the smallest compatible change. Test with isolated synthetic fixtures. Separate intended policy changes from refactoring.
4. Report requirement, owner, evidence, implementation or plan, expected acceptance checks and residual uncertainty. Do not claim application-wide security or live enforcement from local evidence.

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
