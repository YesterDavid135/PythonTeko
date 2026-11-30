import time
from functools import lru_cache

## A
print("---- A ----")
aufrufe = 0


def fib(n):
    global aufrufe
    aufrufe += 1
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


for n in [10, 20, 25]:
    aufrufe = 0
    print(f"fib({n}) = {fib(n)}, Aufrufe: {aufrufe}")

## B
print("---- B ----")
cache = {}


def fib_cache(n):
    global aufrufe
    aufrufe += 1
    if n < 2:
        return n
    if n not in cache:
        cache[n] = fib_cache(n - 1) + fib_cache(n - 2)
    return cache[n]


for n in [10, 20, 25]:
    aufrufe = 0
    print(f"fib_cache({n}) = {fib_cache(n)}, Aufrufe: {aufrufe}")


## C
print("---- C ----")
start = time.perf_counter()
fib(30)
ohne = time.perf_counter() - start

cache = {}
start = time.perf_counter()
fib_cache(30)
mit = time.perf_counter() - start

print(f"fib(30) ohne Cache: {ohne:.4f} s")
print(f"fib(30) mit Cache:  {mit:.6f} s")


## D
print("---- D ----")
@lru_cache
def fib_lru(n):
    if n < 2:
        return n
    return fib_lru(n - 1) + fib_lru(n - 2)


print(f"fib_lru(30) = {fib_lru(30)}")
print(fib_lru.cache_info())
