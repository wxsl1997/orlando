import asyncio
from concurrent.futures import ProcessPoolExecutor


def cpu_heavy(n: int) -> int:
    return sum(i * i for i in range(n))


async def main():
    loop = asyncio.get_running_loop()
    with ProcessPoolExecutor(max_workers=4) as pool:
        results = await asyncio.gather(
            loop.run_in_executor(pool, cpu_heavy, 1_000_000),
            loop.run_in_executor(pool, cpu_heavy, 1_000_000),
            loop.run_in_executor(pool, cpu_heavy, 1_000_000),
            loop.run_in_executor(pool, cpu_heavy, 1_000_000)
        )
    print(results)


if __name__ == "__main__":
    asyncio.run(main())
