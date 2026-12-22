import asyncio
import time

async def do_work(name: str, delay: float):
    await asyncio.sleep(delay)
    return name

async def main():
    start = time.perf_counter()
    results = await asyncio.gather(
        do_work("A", 1.0),
        do_work("B", 2.0),
        do_work("C", 3.0)
    )
    print(f"Results: {results}")
    print(f"Total time: {time.perf_counter() - start:.1f}s")

asyncio.run(main())