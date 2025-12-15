import time
import math
import threading
import multiprocessing


N_TASKS = 8
RANGE_START = 2
RANGE_END = 2_000_000


# Функции для работы с простыми числами
def is_prime(n: int) -> bool:
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    limit = int(math.sqrt(n)) + 1
    for d in range(3, limit, 2):
        if n % d == 0:
            return False
    return True


def count_primes_in_range(start: int, end: int) -> int:
    cnt = 0
    for x in range(start, end):
        if is_prime(x):
            cnt += 1
    return cnt


def make_ranges(n_tasks, start, end):
    step = (end - start) // n_tasks
    ranges = []
    cur = start
    for _ in range(n_tasks):
        nxt = cur + step
        ranges.append((cur, nxt))
        cur = nxt
    return ranges


# последовательный вариант
def run_sequential():
    ranges = make_ranges(N_TASKS, RANGE_START, RANGE_END)

    start = time.perf_counter()
    results = [count_primes_in_range(a, b) for a, b in ranges]
    duration = time.perf_counter() - start

    print("Последовательный подсчёт простых")
    print("Диапазоны:", ranges)
    print("Результаты по диапазонам:", results)
    print("Суммарно простых:", sum(results))
    print(f"Время: {duration:.3f} сек\n")


# потоки 
def worker_thread(a, b, results, idx):
    results[idx] = count_primes_in_range(a, b)

def run_threads():
    ranges = make_ranges(N_TASKS, RANGE_START, RANGE_END)
    results = [None] * N_TASKS
    threads = []

    start = time.perf_counter()

    for i, (a, b) in enumerate(ranges):
        t = threading.Thread(target=worker_thread, args=(a, b, results, i))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    duration = time.perf_counter() - start
    print("Поточный подсчёт простых")
    print("Диапазоны:", ranges)
    print("Результаты по диапазонам:", results)
    print("Суммарно простых:", sum(results))
    print(f"Время: {duration:.3f} сек\n")


# процессы
def run_processes():
    n_procs = min(N_TASKS, multiprocessing.cpu_count())
    ranges = make_ranges(n_procs, RANGE_START, RANGE_END)

    start = time.perf_counter()

    with multiprocessing.Pool(processes=n_procs) as pool:
        results = pool.starmap(count_primes_in_range, ranges)

    duration = time.perf_counter() - start
    print("Процессный подсчёт простых")
    print("Диапазоны:", ranges)
    print("Результаты по диапазонам:", results)
    print("Суммарно простых:", sum(results))
    print(f"Время: {duration:.3f} сек\n")


if __name__ == "__main__":
    run_sequential()
    run_threads()
    run_processes()
