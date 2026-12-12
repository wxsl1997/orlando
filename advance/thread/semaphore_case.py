import threading
import time

sem = threading.Semaphore(3)  # 最多 3 个线程同时进入


def limited_task(i):
    with sem:
        print(f"task {threading.current_thread()} running")
        time.sleep(1)


if __name__ == '__main__':
    for num in range(10):
        sub_thread = threading.Thread(target=limited_task, args=(1.0,), name=f'thread-{num}')
        sub_thread.start()
