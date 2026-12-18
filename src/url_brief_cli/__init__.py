import asyncio
import time

from url_brief_cli.fetcher import PageFetcher

async def main() -> None:
    urls = [
        "https://httpbin.org/delay/2",
        "https://httpbin.org/delay/2",
        "https://httpbin.org/delay/2"
        ]
    
    async with PageFetcher(timeout=5.0) as fetcher: # async with is used when we want the resources to be cleaned up after we are done with them, even if an error occurs. This is important for network clients like httpx.AsyncClient, which need to be closed properly to free up resources. like the __aenter__ and __aexit__ methods in the PageFetcher class, which handle the acquisition and release of the httpx.AsyncClient resource.
        start = time.perf_counter()
        results = await fetcher.fetch_many(urls)
        valid_pages = [(url, text) for url , status, text in results if status == 200 and text is not None]
        elapsed = time.perf_counter() - start

    print(valid_pages)
    # print(f"Concurrent calls: {elapsed:.2f} seconds")
    # for r in results:
    #     print(r)

def run() -> None:
    asyncio.run(main())