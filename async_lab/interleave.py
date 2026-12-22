# My rule: calling blocking functions like time.sleep in the event loop freezes all other coroutines.

import asyncio
import time                                # added

async def worker(name, delay):
    for step in range(1, 4):
        print(f"{name} step {step}")
        if name == "A" and step == 1:      # added
            await asyncio.sleep(2)         # added: non-blocking alternative
        await asyncio.sleep(delay)

async def main():
    await asyncio.gather(
        worker("A", 0.5),
        worker("B", 0.3),
    )

start = time.perf_counter()
asyncio.run(main())
print(f"Total: {time.perf_counter() - start:.1f}s")