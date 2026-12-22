import asyncio
import time

import httpx

from app.config import DevelopmentConfig

BASE_URL = DevelopmentConfig.SLOW_SERVICE_URL + "/nutrition/"


async def fetch(client, ingredient):
    response = await client.get(BASE_URL + ingredient)
    response.raise_for_status()
    return response.json()


async def fetch_with_timeout(client, ingredient, seconds):
    try:
        await asyncio.wait_for(fetch(client, ingredient), timeout=seconds)
        return f"{ingredient}: ok"
    except TimeoutError:
        return f"{ingredient}: timed out after {seconds}s"


async def run(label, limits):
    async with httpx.AsyncClient() as client:
        start = time.perf_counter()
        results = await asyncio.gather(
            *[fetch_with_timeout(client, name, secs) for name, secs in limits.items()]
        )
        elapsed = time.perf_counter() - start
    print(f"{label}: {elapsed:.2f}s {results}")


async def main():
    await run("all succeed", {"milk": 2, "rice": 2, "flour": 2})
    await run("one times out", {"milk": 2, "rice": 0.5, "flour": 2})
    await run("all time out", {"milk": 0.5, "rice": 0.5, "flour": 0.5})


if __name__ == "__main__":
    asyncio.run(main())