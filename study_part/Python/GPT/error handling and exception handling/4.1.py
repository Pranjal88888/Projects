import asyncio

async def good():
    await asyncio.sleep(1)
    return "success"

async def bad():
    await asyncio.sleep(1)
    raise ValueError("failure")

async def main():
    results = await asyncio.gather(
        good(),
        bad()
    )
    print(results)

asyncio.run(main())
