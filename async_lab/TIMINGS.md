# Synchronous baseline timings

Service: http://127.0.0.1:5001
Script: async_lab/sync_baseline.py

one-call total: 1.02s
three-call total: 3.01s
five-call total: 5.02s

Notes: All calls made sequentially with httpx.Client(). Each call takes ~1s, so total time grows linearly with the number of calls.
@'

$path = "async_lab\TIMINGS.md"
$old = ((Get-Content $path -Raw) -split "(?m)^## Fan-out endpoint")[0].TrimEnd()
$new = @'
## Fan-out endpoint: GET /recipes/<id>/nutrition

Recipe 1 (Shakshuka), 6 ingredients, one slow-service call each, 2s timeout per call.
Measured with curl, one run each.

| Version | Service UP | Service DOWN |
|---|---|---|
| Sequential | 6.14s, 200, all ok | 12.06s, 200 |
| Concurrent (gather) | 1.03s, 200, all ok | 2.02s, 200, all fallback |

### Observations
- UP: sequential adds up 6 waits of about 1s. Concurrent takes about as long as one call.
- DOWN: each call used its full 2s limit. Sequential paid that 6 times, concurrent paid it once.
- The app never crashed. Failed ingredients come back as "fallback" with null nutrition.
- Separate test with a 0.5s limit: all 6 fell back in 0.61s.

### Why async + gather
This endpoint makes one HTTP call per ingredient and spends almost all its time waiting, so overlapping the waits cut 6.14s to 1.03s. A sequential view gets slower with every ingredient, and with the service down it kept the client waiting 12.06s instead of 2.02s. Threads would probably be about as fast (not measured here), but wait_for can cancel a slow call, while a running thread can't easily be stopped.
'@
Set-Content $path -Value ($old + "`r`n`r`n" + $new) -Encoding utf8
Get-Content $path