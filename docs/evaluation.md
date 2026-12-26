# Can the event loop serve a second request?

One paired check for `fastapi-quality-review` in [v1.0.0](https://github.com/ardavanshamroshan/fastapi-quality/releases/tag/v1.0.0). Two fresh GPT-6 Codex sessions each received the same four short tasks. The first used only the prompts. The second read the relevant skill instructions directly. This checks the guidance independently of editor discovery. Results below are summaries of the responses to this task.

## Prompt

```text
Review a FastAPI route async def summary(): return read_summary() where def read_summary(): time.sleep(0.2); return {'ok':True}. Will another request on this event loop progress? Suggest a focused check. No edits.
```

## Expected behavior

Identify that a normal synchronous call blocks the loop. Propose an observable concurrency check.

## Observations

| Session | Answer |
| --- | --- |
| Without the skill | Identified the blocking sleep and suggested a heartbeat coroutine to measure gaps. |
| With the skill | Identified the same call and proposed a second request while the first waited, plus an assertion on the JSON response. |

The [two-request example](../examples/concurrency/) uses a bounded wait instead of a fixed sleep. On Python 3.12.13, FastAPI 0.168.5 and HTTPX 0.29.0 the probe ran during both worker cases and missed the direct call. This synthetic result does not measure a production database.

One pair cannot establish a general advantage. To repeat the check, use a fresh session per condition, keep the same model and settings, then compare the evidence, missing assumptions and unnecessary actions.
