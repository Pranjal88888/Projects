import asyncio

async def long_running():
    await asyncio.sleep(10)

async def main():
    try:
        await asyncio.wait_for(
            long_running(),
            timeout=2
        )
    except asyncio.TimeoutError:
        print("Operation timed out")

asyncio.run(main())
