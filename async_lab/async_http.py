import asyncio
import time

import httpx

BASE_URL = "http://127.0.0.1:5001/nutrition/"


async def fetch(client, ingredient):
    response = await client.get(BASE_URL + ingredient)
    response.raise_for_status()
    return response.json()


async def run_series(label, ingredients):
    async with httpx.AsyncClient() as client:
        start = time.perf_counter()
        # Build the coroutines; nothing is sent yet
        coros = [fetch(client, ingredient) for ingredient in ingredients]
        # Run them all concurrently and wait for every result
        results = await asyncio.gather(*coros)
        end = time.perf_counter()
    print(f"{label} async gather total: {end - start:.2f}s ({len(results)} results)")


async def main():
    await run_series("one-call", ["eggs"])
    await run_series("three-call", ["milk", "rice", "flour"])
    await run_series("five-call", ["butter", "sugar", "chicken", "tomato", "onion"])


if __name__ == "__main__":
    asyncio.run(main())