import asyncio
import time

from url_brief_cli.fetcher import PageFetcher

async def main() -> None:
    async with PageFetcher(timeout=5.0) as fetcher: # async with is used when we want the resources to be cleaned up after we are done with them, even if an error occurs. This is important for network clients like httpx.AsyncClient, which need to be closed properly to free up resources. like the __aenter__ and __aexit__ methods in the PageFetcher class, which handle the acquisition and release of the httpx.AsyncClient resource.
        start = time.perf_counter()

        t1 = time.perf_counter()
        result1 = await fetcher.fetch_one("https://httpbin.org/delay/2")
        print(f"Request 1: {time.perf_counter() - t1:.2f}s")

        t2 = time.perf_counter()
        result2 = await fetcher.fetch_one("https://httpbin.org/delay/2")
        print(f"Request 2: {time.perf_counter() - t2:.2f}s")

        t3 = time.perf_counter()
        result3 = await fetcher.fetch_one("https://httpbin.org/delay/2")
        print(f"request 3: {time.perf_counter() - t3:.2f}s")

        elapsed = time.perf_counter() - start
        print(f"Sequential: {elapsed:.2f} seconds")

def run() -> None:
    asyncio.run(main())