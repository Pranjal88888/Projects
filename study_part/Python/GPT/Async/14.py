import asyncio
import aiohttp

async def fetch(session, url):
    async with session.get(url) as response:
        return await response.text()

async def main():
        urls=[
            "https://example.com",
            "https://python.org",
            "https://github.com"
        ]
        async with aiohttp.ClientSession()as session:
            tasks=[
                fetch(session, url)
                for url in urls
            ]
            pages=await asyncio.gather(*tasks)

            print(len(pages))

asyncio.run(main())