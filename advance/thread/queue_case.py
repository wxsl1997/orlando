import queue
import threading
import time

q = queue.Queue()
result: list[int] = []


def worker():
    while True:
        # 阻塞队列,等待获取数据
        item = q.get()
        if item is None:  # 哨兵：结束信号
            print(f'item is none, thread:{threading.current_thread()}')
            q.task_done()
            break
        result.append(item)
        print(f'append item:{item}, thread:{threading.current_thread()}')
        q.task_done()


if __name__ == '__main__':
    threads = [threading.Thread(target=worker) for _ in range(4)]
    for t in threads:
        t.start()

    for i in range(10):
        time.sleep(1.0)
        q.put(i)
    for _ in threads:
        q.put(None)  # 每个线程一个哨兵

    q.join()  # 等所有任务被 task_done
    for t in threads:
        t.join()  # 等线程真正退出

    print(f"result:{result}")
