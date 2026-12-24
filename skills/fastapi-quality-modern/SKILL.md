---
name: fastapi-quality-modern
description: Assess or apply version-compatible Python, FastAPI, Pydantic and ORM changes. Use for deprecations, runtime support and dependency upgrade planning.
license: MIT
---

# Assess Python and FastAPI compatibility

Default to analysis. Distinguish compatible source changes, dependency upgrades and API migrations. Change dependencies only when that scope is explicit.

1. Identify the package actually deployed. Compare Python support, direct requirements, lock selections, installed metadata and CI, container and worker runtimes. Optionally run `python3 -I -S -B <skill-dir>/scripts/profile.py <package-dir>` with Python 3.11+ for selected file metadata. It does not import the target app. Skip when commands are excluded.
2. Apply [version decisions](references/versions.md). Check each claim against the supported release, official migration notes or installed implementation. Classify broken now, required for target, officially deprecated, optional, team preference or unverified. A newer spelling alone carries no urgency.
3. For each material item give affected usage, source, smallest supported change and a differential test. Preserve older consumer contracts. Keep format changes separate. State any version you could not verify.
4. For authorized edits, resolve compatibility in dependency order, inspect the resulting lock diff and test affected imports, serialization, validation, lifespan and worker startup in isolation. Include a recovery plan for incompatible changes.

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
