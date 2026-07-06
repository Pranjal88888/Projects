import asyncio

async def worker():
    try:
        while True:
            print("Working")
            await asyncio.sleep(1)

    except asyncio.CancelledError:
        print("Task cancelled")
        raise
async def main():
    task = asyncio.create_task(worker())

    await asyncio.sleep(3)

    task.cancel()

    try:
        await task
    except asyncio.CancelledError:
        await asyncio.sleep(2)
        print("Main received cancellation")

asyncio.run(main())
