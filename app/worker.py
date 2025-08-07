# worker.py
import time
from concurrent.futures import ThreadPoolExecutor, as_completed


# Funcția care va fi rulată în thread

def do_work(task_id):
    print(f"Task {task_id} started")
    time.sleep(1)  # simulare de muncă (ex: apel API, download, etc.)
    print(f"Task {task_id} finished")
    return f"Result from task {task_id}"


# Funcția care lansează thread pool-ul

def run_thread_pool(num_tasks=5, num_threads=3):
    results = []

    with ThreadPoolExecutor(max_workers=num_threads) as executor:
        # Trimitem toate task-urile spre execuție
        futures = [executor.submit(do_work, i) for i in range(num_tasks)]

        # Colectăm rezultatele pe măsură ce task-urile termină
        for future in as_completed(futures):
            result = future.result()
            results.append(result)

    return results


# Cod de test – rulează doar dacă e apelat direct
if __name__ == "__main__":
    final_results = run_thread_pool(num_tasks=10, num_threads=4)
    print("All results:")
    for res in final_results:
        print(res)
