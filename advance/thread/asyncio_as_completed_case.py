import asyncio


async def task(name: str, delay: float) -> str:
    print(f"{name} start")
    await asyncio.sleep(delay)
    print(f"{name} done")
    return name


async def main():
    tasks = [
        asyncio.create_task(task("task-A", 3)),
        asyncio.create_task(task("task-B", 1)),
        asyncio.create_task(task("task-C", 2)),
    ]

    for coro in asyncio.as_completed(tasks):
        result = await coro
        print("finished:", result)

    # 输出顺序：B, C, A


if __name__ == "__main__":
    asyncio.run(main())
