---
name: fastapi-quality-teach
description: Coach a Python or FastAPI developer from a concrete code sample. Use for mentoring, feedback and exercises grounded in demonstrated decisions.
license: MIT
---

# Coach a Python developer

Use code as evidence for a learning goal. Stay read-only. Separate decisions visible in the sample, the learner's own explanation, practice areas and abilities that have not been observed. Avoid inferring seniority from project quality or assigning authorship to generated code.

1. Choose one consequential decision. Explain what already works, where requirements put pressure on it and when the current approach is sufficient. Use [Python decisions](references/python.md) for concrete trade-offs.
2. Offer one small example, a counterexample, version-matched reading and an exercise with a measurable outcome. Ask the learner to predict the result before suggesting an answer. Offer a hint before a solution when coaching.
3. For beginners trace values and effects. For experienced developers vary one constraint, such as changing an in-memory result to a stream. For a lead, give independent verification criteria. Keep personal feedback private.
4. Example exercise — Given a PATCH handler, distinguish an omitted field, explicit null, false and zero. Change one requirement to make null invalid. Evaluate request behavior, stored state, response schema and the developer's explanation.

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
