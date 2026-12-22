# Development helpers with import side effects

Check the distribution, version and actual binding before acting. These examples describe [pydd-web 0.2.4](https://github.com/ardavanshamroshan/pydd/tree/34c2a56d6a3e40cea89ddcdc232efee99dc4f7b8/src/pydd) and [pydump-dd 0.2.4](https://github.com/ardavanshamroshan/pydump/tree/230d000ac1fd6bf3df1a515a290ea8c32d94f60a/src/pydump). Other versions or similarly named packages may behave differently.

| Context | Observable behavior |
|---|---|
| Import `pydump` | Installs `dd` and `dump` in builtins. `dump` writes stderr and returns. `dd` writes stderr and raises SystemExit(1). `render_text` returns text. |
| Import `pydd` | Loads pydump, overrides the built-in helpers and, when FastAPI is importable, patches FastAPI construction. Existing apps are not retroactively wired by this import. |
| Wired HTTP request | `pydd.dd(value)` interrupts the operation with an HTML 500 via DdException. `dump` still writes stderr and continues. |
| Outside HTTP | `pydd.dd(value)` normally exits with status 1. Passing the FastAPI app at boot arms dump responses across the wired app. |

Trace explicit imports, aliases, builtins, startup order and development gates. A locally defined `dump` or `json.dump` is unrelated. A bare helper may be intentional. Deleting a side-effect import or a call whose arguments perform work can change behavior. Do not make a debugger a required dependency, hide warnings globally or remove public functionality from the debugger package itself.

Keep diagnostics local with synthetic, minimal values. Never dump application state or request contents from a real service. If authorized to remove temporary instrumentation, verify normal status, media type, output streams, exit code and app construction in a fresh process. A debugger is no substitute for an assertion or production telemetry.
