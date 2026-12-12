import threading
import time

event = threading.Event()


def waiter():
    print("waiting...")
    # 阻塞直到 set()
    # event.wait(timeout);
    event.wait()
    print("go!")


def setter():
    time.sleep(2.0)
    event.set()
    print("setter")


if __name__ == '__main__':
    waiter_thread = threading.Thread(target=waiter, name="waiter")
    waiter_thread.start()
    setter_thread = threading.Thread(target=setter, name="setter")
    setter_thread.start()

    waiter_thread.join()
    setter_thread.join()
