import asyncio

from url_brief_cli.fetcher import PageFetcher

async def main() -> None:
    async with PageFetcher(timeout=5.0) as fetcher:
        result = await fetcher.fetch_one("https://example.com")
        print(result)

def run() -> None:
    asyncio.run(main())