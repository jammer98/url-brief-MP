import json

import httpx

from url_brief_cli.models import Brief

class BriefSummarizer:
    def __init__(self, api_key: str, model:str = "openai/gpt-oss-20b"):
        self.api_key = api_key
        self.model = model

    def _build_promt(self, pages: list[tuple[str, str]]) -> str:
        sections = "\n\n".join(
            f"Source: {url}\n{text[:3000]}" for url, text in pages
        )
        return (
            "Summarize the following web pages into a structured brief. "
            "Respond with ONLY a JSON object, no markdown fences, no extra text, "
            "matching exactly this shape:\n"
            '{"title": "...", "summary": "...", "key_points": ["...", "..."], "sources": ["..."]}\n\n'
            f"{sections}"
        )
    #this fucntion starts with _ this signals that this function is an intrenal implementaion detail, not to be called from outside the class

    async def summarize(self, pages: list[tuple[str, str]]) -> Brief:
        prompt = self._build_promt(pages)


        async with httpx.AsyncClient(timeout=30.0) as client:
            resp = await client.post(
                "https://api.groq.com/openai/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "content-type": "application/json",
                },
                json={
                    "model": self.model,
                    "max_tokens": 1024,
                    "messages": [{"role": "user", "content": prompt}]
                },
            )

            if resp.status_code != 200:
                print(f"ERROR: {resp.status_code} {resp.text}")
                resp.raise_for_status()
            resp.raise_for_status()
            data = resp.json()

        raw_text = data["choices"][0]["message"]["content"] #this is the groq / openai response style

        try:
            parsed = json.loads(raw_text)
        except json.JSONDecodeError:
            print("RAW MODEL OUTPUT (failed to parse as json):")
            print(raw_text)
            raise

        return Brief(**parsed) # unpacks dict 