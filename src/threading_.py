import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from queue import Queue


# --- Lock ---
counter = 0
lock = threading.Lock()


def bump() -> None:
    global counter
    for _ in range(1000):
        with lock:
            counter += 1


# --- Thread ---
def run_threads() -> None:
    t1 = threading.Thread(target=bump)
    t2 = threading.Thread(target=bump)
    t1.start()
    t2.start()
    t1.join()
    t2.join()


# --- Queue ---
def run_queue_demo() -> None:
    q: Queue[int] = Queue()

    def producer() -> None:
        for i in range(5):
            q.put(i)
        q.put(-1)

    def consumer() -> None:
        while True:
            item = q.get()
            if item == -1:
                break
            time.sleep(0.01)

    pt = threading.Thread(target=producer)
    ct = threading.Thread(target=consumer)
    pt.start()
    ct.start()
    pt.join()
    ct.join()


# --- ThreadPoolExecutor ---
def work(n: int) -> int:
    return n * n


def run_pool() -> None:
    with ThreadPoolExecutor(max_workers=4) as ex:
        futures = [ex.submit(work, i) for i in range(8)]
        _ = [f.result() for f in as_completed(futures)]


if __name__ == "__main__":
    run_threads()
    run_queue_demo()
    run_pool()
