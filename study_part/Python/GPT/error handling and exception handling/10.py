import asyncio

async def worker1():
    await asyncio.sleep(3)
    raise ValueError("Worker1 Failed") 

async def worker2():
    await asyncio.sleep(5)
    print("Done")

async def main():
    try:
        async with asyncio.TaskGroup() as tg:
            tg.create_task(worker1())
            tg.create_task(worker2())

    except* ValueError as e:
        print("Caught: ", e)

asyncio.run(main())
