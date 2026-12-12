import threading

lock = threading.RLock()


def outer():
    with lock:
        print('outer lock')
        inner()


def inner():
    # 同一线程再次获取，不会死锁
    with lock:
        print('inner lock')
        pass


if __name__ == '__main__':
    outer()
