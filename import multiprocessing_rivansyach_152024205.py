import multiprocessing
import time


def worker(task_queue, worker_id):
    while not task_queue.empty():
        try:
            task = task_queue.get_nowait()

            print(f"Worker {worker_id} mengerjakan task {task}")

            time.sleep(0.2)

        except:
            break


if __name__ == '__main__':
    task_queue = multiprocessing.Queue()

    for i in range(20):
        task_queue.put(i)

    processes = []

    start_total = time.time()

    for i in range(4):
        p = multiprocessing.Process(target=worker, args=(task_queue, i+1))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    end_total = time.time()

    print(f"\nTotal Execution Time: {end_total-start_total:.2f} detik")