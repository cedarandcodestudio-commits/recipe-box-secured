import time
import json
from urllib.request import urlopen

BASE_URL = "http://127.0.0.1:5001/nutrition/"

def fetch(ingredient):
    with urlopen(BASE_URL + ingredient) as response:
        return json.load(response)

def run_series(label, ingredients):
    start = time.perf_counter()
    for ingredient in ingredients:
        fetch(ingredient)
    end = time.perf_counter()
    print(f"{label} total: {end - start:.2f}s")

run_series("one-call", ["eggs"])
run_series("three-call", ["milk", "rice", "flour"])
run_series("five-call", ["butter", "sugar", "chicken", "tomato", "onion"])