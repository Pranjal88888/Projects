import asyncio

async def good():
    await asyncio.sleep(3)
    return"Success"

async def bad():
    await asyncio.sleep(3)
    raise Exception("failure")

async def main():
    results=await asyncio.gather(
        good(),
        bad(),
        return_exceptions=True
    )

    print(results)

asyncio.run(main())