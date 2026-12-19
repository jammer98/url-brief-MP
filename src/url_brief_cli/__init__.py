import asyncio
import os

from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file
from url_brief_cli.fetcher import PageFetcher
from url_brief_cli.summarizer import BriefSummarizer

async def main() -> None:
    urls = [
        "https://en.wikipedia.org/wiki/Python_(programming_language)",
        "https://en.wikipedia.org/wiki/Async/await",
    ]
    
    async with PageFetcher(timeout=5.0) as fetcher: # async with is used when we want the resources to be cleaned up after we are done with them, even if an error occurs. This is important for network clients like httpx.AsyncClient, which need to be closed properly to free up resources. like the __aenter__ and __aexit__ methods in the PageFetcher class, which handle the acquisition and release of the httpx.AsyncClient resource.
        results = await fetcher.fetch_many(urls)

    for url, status, text in results:
        print(f"{url} -> status={status}, text_len={len(text) if text else 0}")

    valid_pages = [
        (url,text) for url, status, text in results
        if status == 200 and text 
    ]

    if not valid_pages:
        print("No valid pages fetched.")
        return 

    summarizer = BriefSummarizer(api_key=os.environ["GROQ_API_KEY"])
    brief = await summarizer.summarize(valid_pages)

    print(f"title: {brief.title}\n")
    print(f"Summary: {brief.summary}\n")
    print("key points:")
    for points in brief.key_points:
        print(f"  - {points}")

def run() -> None:
    asyncio.run(main())