import asyncio
import threading
import time


def blocking_io(path: str) -> str:
    time.sleep(1.0)  # 阻塞操作
    print(f"read path:{path},thread:{threading.current_thread()}")
    return f"read {path}"


async def main():
    results = await asyncio.gather(
        asyncio.to_thread(blocking_io, "a.txt"),
        asyncio.to_thread(blocking_io, "b.txt"),
        asyncio.to_thread(blocking_io, "c.txt"),
    )
    print(results)


if __name__ == "__main__":
    asyncio.run(main())
