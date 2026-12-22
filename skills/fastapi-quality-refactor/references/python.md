# Python decisions that change behavior

Keep the current layout when it serves its callers. Compare a nearby successful example before adding a file.

| Pressure | Start here | Verify |
|---|---|---|
| Small stateless rule | A named function in the owning module. Use a class for meaningful state, lifecycle or collaborating operations. | Callers, defaults, return type and failure semantics. |
| Optional collaborators | Pass the actual callable or object. A narrow Protocol helps when consumers need a documented structural contract. | Real implementations satisfy the same operations, cancellation, retry and error guarantees. Avoid forwarding-only ABCs. |
| Nested conditions | Name the decision or return early. Preserve short-circuit effects and context manager cleanup. | A valid empty string, zero or false survives. Use `is None` only when None represents absence. |
| Mutable data | Check who owns the collection. For per-call state use a fresh value. Prefer a factory for dataclass collection defaults. Inspect Pydantic's own default semantics. | Repeated calls and concurrent callers remain independent. Preserve an intentional cache. |
| Duplicate transformations | Share the business decision when both callers change for the same reason. Use a dataclass for internal structured state where sufficient, a validated model at a trust boundary and TypedDict for static dictionary shape. | Static annotations alone perform no runtime validation. Preserve aliasing, external JSON and mutability. |
| Collection rewrite | Use a comprehension for one clear mapping or filter. Keep a loop when it makes branching or effects explicit. Use a generator only for a genuinely lazy consumer. | Single-pass iteration, order, duplicates, error timing, memory and resources staying open. `any` and `all` may stop early. |
| Broad exception translation | Catch specific anticipated failures near their owner. Preserve exception chaining. Translate domain errors at the adapter and propagate cancellation. | Unexpected failures stay observable. Rollback and close resources through context managers or finally. |
| Hard-to-follow imports | Prefer clear domain names, explicit public exports and one-way dependencies. Preserve supported dotted paths. | Package import, CLI registration, plugin loading, pickled jobs and tests outside the source tree. |

## Applying SOLID without extra layers

- **SRP.** Split independently changing rules. A 12-line function that prices an order, writes it and sends a message may deserve more attention than a long declarative schema.
- **OCP.** Keep a simple conditional for a fixed choice. Use strategies or a registry only when real extension pressure justifies discovery and indirection.
- **LSP and ISP.** Test what a consumer expects on success, failure, cancellation and retries. Expose the smallest useful behavior. Preserve sync versus awaitable contracts.
- **DIP.** Resolve request dependencies at the edge. Plain calls do not resolve FastAPI dependency markers. Supply normal Python arguments to shared code.
- **DRY, KISS and YAGNI.** Compare the cost of duplicate knowledge with the cost of coupling. Keep a simple monolith, feature package or existing router → service → CRUD flow if it works. Skip speculative modules and global helper buckets.
