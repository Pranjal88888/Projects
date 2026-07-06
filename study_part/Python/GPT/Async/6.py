import asyncio


async def worker(name):
    for i in range(6):
        print(f"{name}: {i}")
        await asyncio.sleep(3)

async def main():
    task1= asyncio.create_task(worker("A"))
    task2=asyncio.create_task(worker("B"))
    task3=asyncio.create_task(worker("C"))

    await task1
    await task2
    await task3

asyncio.run(main()) 