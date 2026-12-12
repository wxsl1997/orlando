import asyncio

import aiohttp


async def fetch(session: aiohttp.ClientSession, url: str) -> tuple[str, str]:
    async with session.get(url, timeout=10) as resp:
        body = await resp.text()
        return url, body


async def main():
    urls = [f"http://httpbin.org/delay/1?i={i}" for i in range(10)]

    async with aiohttp.ClientSession() as session:
        tasks = [fetch(session, url) for url in urls]
        results = await asyncio.gather(*tasks)

    for url, body in results:
        print(url, len(body))


if __name__ == "__main__":
    asyncio.run(main())
