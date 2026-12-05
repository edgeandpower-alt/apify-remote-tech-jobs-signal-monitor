from __future__ import annotations
import asyncio, requests
from apify import Actor

async def main() -> None:
    async with Actor:
        inp = await Actor.get_input() or {}
        cat = str(inp.get("category") or "software-dev").strip()
        r = requests.get(f"https://remotive.com/api/remote-jobs?category={cat}&limit=25", headers={"User-Agent": "SmartCalcJobSignal/1.0"}, timeout=15)
        if r.status_code == 200:
            for j in r.json().get("jobs", []):
                await Actor.push_data({
                    "company_name": j.get("company_name", ""),
                    "role_title": j.get("title", ""),
                    "salary": j.get("salary", ""),
                    "publication_date": j.get("publication_date", ""),
                    "job_url": j.get("url", ""),
                })

if __name__ == "__main__":
    asyncio.run(main())
