import asyncio

async def worker():
    for i in range(11):
        print(f"worker:{i}")
        await asyncio.sleep(2)

async def main():
    task=asyncio.create_task(worker())
    print("Doing something else!")
    await asyncio.sleep(3)
    await task

asyncio.run(main())
