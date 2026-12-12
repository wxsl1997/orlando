import threading
import time

cond = threading.Condition()
items: list[int] = []


def consumer():
    with cond:
        while not items:
            print(f"not item, consumer wait, thread:{threading.current_thread()}")
            cond.wait()  # 释放锁并等待
        print(f"got {items.pop(0)}, thread:{threading.current_thread()}")
        time.sleep(1.0)


def producer(num: int):
    with cond:
        items.append(num)
        print(f"producer supply one item, thread:{threading.current_thread()}")
        time.sleep(1.0)
        cond.notify()  # 唤醒一个等待者


if __name__ == '__main__':
    for num in range(5):
        consumer_thread = threading.Thread(target=consumer, name=f'consumer-{num}')
        consumer_thread.start()

    for num in range(5):
        producer_thread = threading.Thread(target=producer, args=(num,), name=f'producer-{num}')
        producer_thread.start()
        time.sleep(1.0)
