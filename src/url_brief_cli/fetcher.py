import httpx

# we are making this is a class beacuse we need multiple request and making a function will be un-feasaible

class PageFetcher:
    def __init__(self, timeout: float = 10.0):
        self.timeout = timeout
        self.client : httpx.AsyncClient | None = None   #this is None because creating the client is "aquire" step and we want that to happen at a very specific and controlled momement 

    async def __aenter__(self): # this is the aquire step (Resources that need guaranteed cleanup (files, network clients, database connections) follow a pattern: acquire, use, release — and release must happen even if something goes wrong in the middle.)
        self.client = httpx.AsyncClient(timeout=self.timeout)
        return self 

    async def __aexit__(self, *exc):
        await self.client.aclose()

    async def fetch_one(self, url:str) -> tuple[str, int | None, str | None]:
        try:
            resp = await self.client.get(url, follow_redirects=True)
            return (url, resp.status_code, resp.text)
        
        except httpx.TimeoutException:
            return (url, None, None)

        except httpx.RequestError:
            return (url, None, None)

