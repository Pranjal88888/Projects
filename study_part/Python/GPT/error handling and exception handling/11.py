import asyncio

async def task1():
    raise ValueError("Value error")

async def task2():
    raise RuntimeError("Runtime error")

async def main():
    try:
        async with asyncio.TaskGroup() as tg:
            tg.create_task(task1())
            tg.create_task(task2())

    except* ValueError as e:
        print("Handled ValueError")

    except* RuntimeError as e:
        print("Handled RuntimeError")

asyncio.run(main())
