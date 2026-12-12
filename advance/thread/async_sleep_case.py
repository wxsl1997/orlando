import asyncio
import time


async def ticker(name, n=5):
    for current in range(n):
        print(f"{name}: {current}  at t={time.perf_counter() - START:.2f}")
        await asyncio.sleep(0.5)


async def blocker():
    await asyncio.sleep(0.2)
    print(f"blocker: start sleep at t={time.perf_counter() - START:.2f}")
    time.sleep(2)  # ❌ 阻塞
    print(f"blocker: woke at t={time.perf_counter() - START:.2f}")


async def main():
    global START
    START = time.perf_counter()
    await asyncio.gather(ticker("A"), ticker("B"), blocker())


if __name__ == '__main__':
    """ 协程里面的阻塞操作会阻塞其它的任务
    A: 0  at t=0.00
    B: 0  at t=0.00
    A: 1  at t=0.50
    B: 1  at t=0.50
    blocker: start sleep at t=0.50
                                      ← 这 2 秒里 A、B 完全不动
    blocker: woke at t=2.50
    A: 2  at t=2.50                  ← A、B 被拖延了 2 秒
    B: 2  at t=2.50
    """
    asyncio.run(main())
