import asyncio

semaphore = asyncio.Semaphore(3)

async def fetch(i):
    async with semaphore:
        print(f"Request {i}")
        await asyncio.sleep(2)

async def main():
    tasks=[fetch(i) for i in range(10)]

    await asyncio.gather(*tasks)

asyncio.run(main())
