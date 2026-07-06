import requests
import asyncio
import aiohttp

async def fetch():
    async with aiohttp.ClientSession() as session:
        async with session.get(
            "https://jsonplaceholder.typicode.com/posts/1"
        ) as response:
           data=await response.json()
           print(data)

asyncio.run(fetch())
