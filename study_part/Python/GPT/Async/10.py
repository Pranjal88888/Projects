import asyncio

async def generate():
    for i in range (5):
        await asyncio.sleep(1)
        yield i

async def main():
    async for num in generate():
        print(num)

asyncio.run(main())
