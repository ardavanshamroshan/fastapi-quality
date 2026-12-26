# Why can an async endpoint hold up a second request?

An endpoint can return the right JSON and still block other requests. Follow the call inside the endpoint. A direct call to a synchronous helper runs on the event-loop thread, even when the caller uses `async def`. FastAPI handles a synchronous route function differently. See [FastAPI’s explanation of utility functions](https://fastapi.tiangolo.com/async/#other-utility-functions).

## Two requests, one question

[The example](compare.py) gives a synchronous helper a bounded wait. A second request to `/probe` tries to release it. Can the probe run before the helper finishes? The event loop receives a signal as the wait starts. No port opens and no database is involved.

From this directory, using Python 3.10+ in a fresh virtual environment, run the following.

```sh
python -m pip install fastapi==0.168.5 httpx==0.29.0
python compare.py
```

| Route implementation | Probe during wait | Why |
| --- | --- | --- |
| Async function calls the helper directly | No | The loop is busy until the one-second timeout. |
| Synchronous route | Yes | FastAPI runs the route in a worker thread. |
| Async function awaits a worker | Yes | The event loop can dispatch the probe. |

Both responses are checked. The experiment measures ordering, not throughput. A machine that cannot schedule a worker within the timeout may fail the check. A real driver may require thread affinity or a session owned by a single worker. Confirm those constraints and any caller that awaits the route directly before changing code.

## Review exercise

Ask the reviewer to predict the three results from the source first. A useful answer names the direct call, distinguishes it from framework dispatch and preserves the response contract. Then run the example separately and compare.

```text
$fastapi-quality-review
Trace /summary and /probe in examples/concurrency/compare.py.
Where does each helper run? Predict the ordering. Source only.
```
