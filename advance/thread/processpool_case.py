# process_basic.py
import time
from concurrent.futures import ProcessPoolExecutor


def count_primes(limit: int) -> int:
    """纯 CPU 计算：数 limit 以内有多少个质数"""
    count = 0
    for n in range(2, limit):
        is_prime = True
        for d in range(2, int(n ** 0.5) + 1):
            if n % d == 0:
                is_prime = False
                break
        if is_prime:
            count += 1
    return count


if __name__ == "__main__":
    limits = [200_000, 250_000, 300_000, 350_000]

    start = time.perf_counter()
    # 串行
    serial = [count_primes(x) for x in limits]
    print(f"serial: {serial}, {time.perf_counter() - start:.2f}s")

    start = time.perf_counter()
    # 4 个进程并行
    # 进程池必须放在 main 函数里面保护
    with ProcessPoolExecutor(max_workers=4) as pool:
        parallel = list(pool.map(count_primes, limits))
    print(f"parallel: {parallel}, {time.perf_counter() - start:.2f}s")
