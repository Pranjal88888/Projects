import asyncio

async def add(a, b):
    await asyncio.sleep(1)
    return a + b

async def main():
    result = await add(10, 40)
    print(result)

asyncio.run(main())
