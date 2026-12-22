# From Laravel Quality to Python

[Back to installation](../README.md) · [Trial prompts](trials.md)

A useful review starts by asking who calls this code, what they rely on and which resources must survive until the operation finishes. Keep the responsibilities that made the Laravel skills useful. Let Python express them in the simplest form.

## Translate the engineering problem

| Familiar Laravel concern | Python or FastAPI approach | Common mistake |
|---|---|---|
| Form Request | Typed path, query and header values. Use validated body schemas for structured JSON. Preserve form, file and raw-body semantics. | Adding a wrapper class for a single integer, or expecting a Python type hint alone to validate a CLI input. |
| Thin controller | A path operation translates HTTP and calls the current owner. A simple read may be direct. | Moving the same decisions into one giant dependencies module. |
| IoC and policy | Resolve request context with a dependency where useful. Pass concrete values into ordinary Python functions and enforce the applicable policy. | Calling a dependency-marked function outside FastAPI and expecting automatic resolution. |
| Service, action or repository | Start with an existing function, module or object. Preserve a useful service or CRUD layer. | Adding a class with one forwarding static method per function. |
| Eloquent, accessors and resources | Trace ORM queries through properties, attribute-based serialization, computed fields and templates. Select only approved output fields. | Hiding repeated database work in a serializer or assuming an ORM instance is always safe to return. |
| Queued job | Establish the required delivery guarantee and worker lifetime. | Treating a response sent to the caller as proof a task completed. |
| Artisan, container boot and providers | Trace CLI commands, package imports, router registration, plugin entry points and lifespan. | Removing an apparently unused import that registers behavior. |
| Composer and framework updates | Compare Python support, project metadata, active extras, locks, CI and installed versions. | Reading a minimum constraint as the deployed version. |

## Example 1 · A Pythonic cleanup

A business rule allows zero attempts. Only a missing or null value should use the configured default.

```python
# Loses a deliberate zero.
attempts = settings.get("attempts") or 3
```

```python
configured = settings.get("attempts")
attempts = 3 if configured is None else configured
```

When explicit null is invalid, reject it at the input boundary instead. Use `settings.get("attempts", 3)` if absence alone means default. This is a behavior decision. A cleanup skill should flag the difference before changing it.

## Example 2 · A PATCH body in Pydantic v2

```python
from pydantic import BaseModel

class LessonPatch(BaseModel):
    description: str | None = None

unchanged = LessonPatch().model_dump(exclude_unset=True)
cleared = LessonPatch(description=None).model_dump(exclude_unset=True)

assert unchanged == {}
assert cleared == {"description": None}
```

If clearing is allowed, `exclude_none=True` loses information. Keep the authorization and write mapping separate. One schema can serve this input. An internal DTO, repository and global base model are optional.

## Example 3 · Resource lifetime

A streamed export reads rows after the handler returns. Draw the sequence of dependency entry, query, first byte, final byte or disconnect and cleanup. In supported FastAPI versions a function-scoped yield dependency exits before sending the response. Closing the session there can be wrong for this stream. If authorization alone used the session, earlier release may be useful. Never move a required commit into cleanup after a success response has already been sent.

## What the supplied sources contributed

| Reading | Keep | Qualify |
|---|---|---|
| [Zhanymkanov · FastAPI Best Practices](https://github.com/zhanymkanov/fastapi-best-practices) | Feature ownership, reusable dependencies, async call paths, migrations, query shape and test overrides. | No universal `src/` layout, database JSON construction, fixed serialization count or async-only test client. |
| Abirami · *FastAPI Best Practices: A Complete Guide for Building Production-Ready APIs* | Blocking I/O, lifespan, reusable clients and testing. | Sharing an engine differs from sharing a session. Moving sync database calls into an async route can still block. |
| Kasim Segun · *FastAPI Best Practices for Production APIs* | Configuration, explicit responses, precision, errors, readiness, caching and observability. | Confirm Pydantic generation, runtime support and actual worker budgets before adopting snippets. |
| Mohammad · *Structuring a FastAPI Project: Best Practices* | Clear application composition, router registration and schema ownership. | A creation schema containing a password is unsuitable as the public response contract. Keep layers proportional. |
| Priya Mehta · *FastAPI Security Best Practices: A 2026 Guide* | Independent authorization rules, configured identity validation, private data handling and delivery requirements. | Docs visibility and rate policy depend on intended clients. Respect the application's approved controls. |
| [FastAPI Best Architecture](https://github.com/fastapi-practices/fastapi-best-architecture) and the supplied quick start and pagination pages | Distinguish schema, routing, business decisions and data access. Preserve filters, stable pagination, transactions and policy scope. | PostgreSQL, Snowflake IDs, Redis, Celery, uv and a three-tier layout are template choices. Verify actual query binding and response envelopes on the target version. |

## Debugging packages

Read the [development helper notes](../skills/fastapi-quality-cleanup/references/debug.md) for pydd and pydump. A debugger library should retain its advertised debug API. An application should keep temporary inspection separate from its production behavior. Prefer synthetic values and a fresh process for testing import-time changes.

## Further reading

- [FastAPI async execution](https://fastapi.tiangolo.com/async/) and [dependency lifetime](https://fastapi.tiangolo.com/advanced/advanced-dependencies/)
- [FastAPI response models](https://fastapi.tiangolo.com/tutorial/response-model/) and [dependency overrides](https://fastapi.tiangolo.com/advanced/testing-dependencies/)
- [SQLAlchemy asyncio](https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html) and [Pydantic migration](https://docs.pydantic.dev/latest/migration/)
- [Python context managers](https://docs.python.org/3/library/contextlib.html) and [Python typing](https://docs.python.org/3/library/typing.html)
- [Python design decisions](../skills/fastapi-quality-refactor/references/python.md) and [workflow checks](../skills/fastapi-quality-audit/references/workflows.md)
