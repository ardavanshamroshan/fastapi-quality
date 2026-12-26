# Development helpers with import side effects

Check local dependency metadata and the actual binding. The examples describe pydd-web 0.2.4 (revision `34c2a56`) and pydump-dd 0.2.4 (revision `230d000`). Other versions may differ. If the binding cannot be verified locally, state the uncertainty. The table describes behavior, not actions to perform.

| Context | Observable behavior |
|---|---|
| Import `pydump` | Installs `dd` and `dump` in builtins. `dump` writes stderr and returns. `dd` writes stderr and raises SystemExit(1). `render_text` returns text. |
| Import `pydd` | Loads pydump, overrides the built-in helpers and, when FastAPI is importable, patches FastAPI construction. Existing apps are not retroactively wired by this import. |
| Wired HTTP request | `pydd.dd(value)` interrupts the operation with an HTML 500 via DdException. `dump` still writes stderr and continues. |
| Outside HTTP | `pydd.dd(value)` normally exits with status 1. Passing the FastAPI app at boot arms dump responses across the wired app. |

Trace explicit imports, aliases, builtins, startup order and development gates. A locally defined `dump` or `json.dump` is unrelated. A bare helper may be intentional. Deleting a side-effect import or a call whose arguments perform work can change behavior. Do not make a debugger a required dependency, hide warnings globally or remove public functionality from the debugger package itself.

When reviewing removal of temporary instrumentation, propose assertions for normal status, media type, output streams, exit code and app construction. Keep real request data and application state out of the report.
