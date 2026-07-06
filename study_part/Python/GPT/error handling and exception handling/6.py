import asyncio

async def worker():
    await asyncio.sleep(1)
    raise ValueError("Boom")

async def main():
    asyncio.create_task(worker())

    await asyncio.sleep(2)

asyncio.run(main())
