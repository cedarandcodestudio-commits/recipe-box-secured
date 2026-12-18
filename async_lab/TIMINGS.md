# Synchronous baseline timings

Service: http://127.0.0.1:5001
Script: async_lab/sync_baseline.py

one-call total: 1.02s
three-call total: 3.01s
five-call total: 5.02s

Notes: All calls made sequentially with httpx.Client(). Each call takes ~1s, so total time grows linearly with the number of calls.
