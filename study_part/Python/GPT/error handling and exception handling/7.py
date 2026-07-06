import asyncio

async def worker():
    raise RuntimeError('Something Failed')

async def main():
    task=asyncio.sleep(0.1)

    if task.exception():
        print(task.exception())

    asyncio.run(main())
    