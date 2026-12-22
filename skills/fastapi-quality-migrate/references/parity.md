# Compatibility and recovery

Build one row per capability. Missing proof remains pending.

| Operation | Current consumer | Proposed path | Required invariant | Evidence | Recovery |
|---|---|---|---|---|---|
| List lessons (example) | Existing console | New endpoint | Same authorized rows, filtering, ordering and page boundaries | Pending comparison on equal sort keys | Keep old reader available |
| Publish draft (example) | Worker and HTTP | Shared operation | One durable transition and one intended delivery | Pending rollback and repeat tests | Keep a single writer and retain old payload reader |

- **HTTP and SDK.** Compare method, path, slash conventions, operation IDs, field aliases, defaults, nullability, status, headers, error details, pagination and client parsing. A schema diff alone cannot show persisted effects.
- **Python library or CLI.** Map import paths, exports, keyword arguments, iterator versus list behavior, exceptions, exit codes and stdout versus stderr. Preserve existing sync callers during an async transition.
- **Runtime.** Mirror reads only when side effects and privacy permit. Never dual-submit mutations by default. Compare job names, old serialized payloads, idempotency, timeouts, cancellation and in-flight retries.
- **Schema.** Expand compatibly, backfill in bounded restartable batches, verify and retire old columns only after consumers move. Keep dated migration steps independent from mutable application models. A routing fallback cannot recover removed data.
- **Exit.** State required evidence, tolerated differences, remaining consumers, rollout owner and recovery trigger. A successful response on a list endpoint cannot establish write parity.
