import threading
import time

N = 50_000_000

def count_up(n):
    for i in range(n):
        pass

def time_single():
    start = time.perf_counter()
    count_up(N)
    end = time.perf_counter()
    print(f"single count_up(N): {end - start:.2f}s")

def time_sequential_split():
    start = time.perf_counter()
    for _ in range(4):
        count_up(N // 4)
    end = time.perf_counter()
    print(f"4x sequential count_up(N//4): {end - start:.2f}s")

def time_threaded_split():
    start = time.perf_counter()
    threads = []
    for _ in range(4):
        t = threading.Thread(target=count_up, args=(N // 4,))
        t.start()
        threads.append(t)
    for t in threads:
        t.join()
    end = time.perf_counter()
    print(f"4x threaded count_up(N//4): {end - start:.2f}s")

time_single()
time_sequential_split()
time_threaded_split()
