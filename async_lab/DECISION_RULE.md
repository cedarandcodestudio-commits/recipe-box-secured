# Decision Rule (DRAFT)

My measurements:
- HTTP, 3 calls to slow service: sync 3.01s, threaded 1.01s
- HTTP, 5 calls: sync 5.02s, threaded 1.01s
- CPU loop (pure Python): single 0.42s, 4x sequential 0.41s, 4x threaded 0.43s

## 1. When I'll use synchronous only
- Few calls, or calls that are already fast.
- Steps that depend on each other (call B needs the result of call A).
- Simplicity matters more than speed. Sync code is easiest to read, debug and test.
- Why not threads/async here: they add complexity without saving meaningful time.

## 2. When I'll use threads
- Several independent I/O tasks that mostly wait (HTTP calls, file or database reads).
- Evidence: 3 calls dropped from 3.01s to 1.01s, and 5 calls from 5.02s to 1.01s. The waits overlapped.
- Works with normal blocking libraries like httpx.Client.
- Why not threads for CPU work: my CPU loop got no faster with threads (0.41s vs 0.43s) because of the GIL.

## 3. When I'd consider async (future)
- Lots of I/O tasks at once (hundreds or thousands of requests or connections).
- Async uses one thread and an event loop, so it scales to many waits with less overhead than one thread per task.
- Needs async-aware libraries (e.g. httpx.AsyncClient) and async/await throughout.
- Why not async for a handful of calls: threads already got me about 1s with simpler code.

## 4. Where processes fit (out of scope to implement here)
- CPU-bound pure Python work that needs real parallelism across cores.
- Each process has its own interpreter and its own GIL, so work can run on several cores at once.
- Why not threads: my CPU test showed threads just take turns under the GIL.
- Trade-off: more memory and startup cost, and data must be passed between processes.

## Quick rule
- Mostly waiting, a few tasks: threads
- Mostly waiting, many tasks: async
- Mostly computing in Python: processes
- Simple, sequential or fast: plain sync
