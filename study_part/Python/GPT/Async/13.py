import asyncio

async def long_task():
    await asyncio.sleep(5)

async def main():
    try:
        await asyncio.await_for(
            long_task(),
            timeout=2
        )
    except asyncio.TimeoutError:
        print("Timed out")

    asyncio.run(main())
    