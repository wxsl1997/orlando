import asyncio

sem = asyncio.Semaphore(3)  # 最多 3 个并发


async def limited(i):
    async with sem:
        print(f"task {i} running")
        await asyncio.sleep(1)


async def main():
    await asyncio.gather(*(limited(i) for i in range(20)))


if __name__ == "__main__":
    asyncio.run(main())
