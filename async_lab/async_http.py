import asyncio
import json
import time
import urllib.request

BASE_URL = "http://127.0.0.1:5001/nutrition/"


def fetch_sync(ingredient):
    with urllib.request.urlopen(BASE_URL + ingredient) as response:
        if response.status >= 400:
            raise urllib.error.HTTPError(
                response.url, response.status, response.reason, response.headers, None
            )
        return json.loads(response.read().decode("utf-8"))


async def fetch(client, ingredient):
    return await asyncio.to_thread(fetch_sync, ingredient)


async def run_series(label, ingredients):
    start = time.perf_counter()
    # Build the coroutines; nothing is sent yet
    coros = [fetch(None, ingredient) for ingredient in ingredients]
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