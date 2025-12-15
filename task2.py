import time
import requests
import threading
import multiprocessing

N_TASKS = 18
URLS = [
    "https://www.example.com",
    "https://www.example.org", 
    "https://www.example.net",

] * 6 

def fetch_url(url):
    try:
        response = requests.get(url, timeout=5)
        return len(response.text)
    except:
        return 0

# последовательный вариант 
def run_sequential():
    start = time.perf_counter()
    results = [fetch_url(url) for url in URLS]
    duration = time.perf_counter() - start

    print("Последовательный GET-запросы")
    print("Кол-во запросов:", len(results))
    print("Средний размер ответа:", sum(results) // len(results))
    print(f"Время: {duration:.3f} сек\n")

# потоки
def worker_thread(url, results, idx):
    results[idx] = fetch_url(url)

def run_threads():
    results = [None] * N_TASKS
    threads = []

    start = time.perf_counter()

    for i, url in enumerate(URLS):
        t = threading.Thread(target=worker_thread, args=(url, results, i))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    duration = time.perf_counter() - start
    print("Поточный GET-запросы")
    print("Кол-во запросов:", len(results))
    print("Средний размер ответа:", sum(results) // len(results))
    print(f"Время: {duration:.3f} сек\n")

# процессы 
def run_processes():
    n_procs = min(N_TASKS, multiprocessing.cpu_count())
    
    start = time.perf_counter()

    with multiprocessing.Pool(processes=n_procs) as pool:
        results = pool.map(fetch_url, URLS)

    duration = time.perf_counter() - start
    print("Процессный GET-запросы")
    print("Кол-во запросов:", len(results))
    print("Средний размер ответа:", sum(results) // len(results))
    print(f"Время: {duration:.3f} сек\n")

if __name__ == "__main__":
    run_sequential()
    run_threads()
    run_processes()
