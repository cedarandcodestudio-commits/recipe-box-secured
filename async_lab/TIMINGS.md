# Synchronous baseline timings

Service: http://127.0.0.1:5001
Script: async_lab/sync_baseline.py

one-call total: 1.02s
three-call total: 3.01s
five-call total: 5.02s

Notes: All calls made sequentially with httpx.Client(). Each call takes ~1s, so total time grows linearly with the number of calls.
@'

## Fan-out endpoint: GET /recipes/<id>/nutrition

Recipe 1 (Shakshuka), 6 ingredients, one slow-service call each (about 1s per call).
Measured with curl, one run each.

| Version | Timeout per call | Total | Result |
|---|---|---|---|
| Before: one at a time | 2s | 6.13s | 6 ok |
| After: asyncio.gather | 2s | 1.12s | 6 ok |
| Fallback test: gather | 0.5s | 0.61s | 6 unavailable, no error page |

### Why async for this endpoint
- Sequential: the waits add up, so 6 ingredients took 6.13s. It would get slower with every ingredient.
- Threads: these should give a similar time, since they tied with gather in my earlier 5-call test. I did not measure them here. I chose async because each call needs a timeout, and wait_for can cancel a slow call, while a running thread cannot easily be stopped.
- Processes: no benefit, because the work is waiting, not computing.

### Timeout and fallback
- 2s leaves room above the normal 1s response. The cost is losing any result that takes longer than 2s.
- An ingredient that fails or times out is marked "unavailable", and the rest are still returned.

### Limits
- Each request still uses one Flask worker. Async makes one request faster, but does not let Flask serve more users at once.
- The recipe lookup is a blocking database query. It is fine here because it is quick and runs before the calls start.
'@ | Add-Content -Path async_lab\TIMINGS.md -Encoding utf8
Get-Content async_lab\TIMINGS.md