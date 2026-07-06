import asyncio

async def task1():
    await asyncio.sleep(5)
    return "Task 1"

async def task2():
    await asyncio.sleep(5)
    return "Task 2"

async def task3():
    await asyncio.sleep(5)
    return "Task 3"

async def main():
    done, pending = await asyncio.wait(
        [asyncio.create_task(task1()),
        asyncio.create_task(task2())],
        return_when=asyncio.FIRST_COMPLETED
    )
    for d in done:
        print(d.result())

asyncio.run(main())
