import asyncio

async def good():
    return "success"

async def bad():
    raise ValueError("Failure")

async def main():
    results=await asyncio.gather(
        good(),
        bad()
    )
    print(results)

asyncio.run(main())
