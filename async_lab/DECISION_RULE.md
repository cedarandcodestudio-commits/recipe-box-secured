Copy-Item async_lab\DECISION_RULE.md async_lab\DECISION_RULE.backup.md

@'
# Decision Rule

## My measurements

| HTTP calls (about 1s each) | Sync | Threads | Async sequential | Async gather |
|---|---|---|---|---|
| 1 | 1.02s | 1.01s | 1.04s | 1.04s |
| 3 | 3.01s | 1.01s | 3.02s | 1.01s |
| 5 | 5.02s | 1.01s | 5.03s | 1.01s |

CPU loop (pure Python): single 0.42s, 4x sequential 0.41s, 4x threaded 0.43s

## 1. When I pick sequential
- There is only one call, or the calls are already fast.
- Each step needs the result of the one before it.
- Evidence: one call took about 1s in every version, so threads and async gained nothing.

## 2. When I pick threads
- I have a handful of independent I/O calls.
- My code or libraries are blocking (like httpx.Client) and I don't want to rewrite them as async.
- Evidence: 5 calls dropped from 5.02s to 1.01s.
- Not for CPU work: my CPU loop went from 0.41s to 0.43s with threads because of the GIL.

## 3. When I pick async I/O with httpx.AsyncClient
- I have many independent I/O calls, or the app is already async.
- My libraries support async, and I run the calls concurrently with asyncio.gather.
- Evidence: 5 calls dropped from 5.03s (awaited one by one) to 1.01s (gather).
- Writing async is not enough: async sequential (5.03s) was no faster than sync (5.02s).

## 4. Threads or async?
- My timings show a tie at 5 calls (1.01s each), so speed does not decide it at this size.
- I choose based on whether my code is blocking or async, and how many calls I have.
- Async should scale better to hundreds of calls because it doesn't need a thread per call. I have not measured this.

## 5. CPU-bound work
- Neither threads nor async helps, because there is no waiting to overlap.
- Processes are the option to look at (not tested here).

## Quick rule
- One call, or dependent steps: sequential
- A few independent waits with blocking code: threads
- Many independent waits with async code: AsyncClient + gather
- Heavy Python computation: processes
'@ | Set-Content -Path async_lab\DECISION_RULE.md -Encoding utf8

Get-Content async_lab\DECISION_RULE.md