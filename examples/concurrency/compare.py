"""Show whether a second ASGI request can progress during synchronous work."""

import asyncio
import threading

import httpx
from fastapi import FastAPI


async def compare(mode: str) -> None:
    app = FastAPI()
    loop = asyncio.get_running_loop()
    started = asyncio.Event()
    release = threading.Event()
    finished = threading.Event()

    def read_summary() -> dict[str, bool]:
        loop.call_soon_threadsafe(started.set)
        # Bound the wait even if the second request cannot run.
        release.wait(timeout=1.0)
        finished.set()
        return {"ok": True}

    async def direct():
        return read_summary()

    async def offloaded():
        return await asyncio.to_thread(read_summary)

    routes = {"direct": direct, "sync-route": read_summary, "offloaded": offloaded}
    app.get("/summary")(routes[mode])

    @app.get("/probe")
    async def probe():
        concurrent = not finished.is_set()
        release.set()
        return {"concurrent": concurrent}

    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        pending = asyncio.create_task(client.get("/summary"))
        try:
            await asyncio.wait_for(started.wait(), timeout=5)
            response = await client.get("/probe")
        finally:
            release.set()
            summary = await pending

    response.raise_for_status()
    summary.raise_for_status()
    if summary.json() != {"ok": True} or response.json() != {"concurrent": mode != "direct"}:
        raise AssertionError((mode, summary.json(), response.json()))
    print(f"{mode}: probe ran during wait = {response.json()['concurrent']}, summary OK")


async def main() -> None:
    for mode in ("direct", "sync-route", "offloaded"):
        await compare(mode)


if __name__ == "__main__":
    asyncio.run(main())
