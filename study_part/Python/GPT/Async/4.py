import asyncio

async def square(x):
    await asyncio.sleep(1)
    return x * x

async def main():
    results=await asyncio.gather(
        square(int(input("Enter the numer to square: "))),
        square(3),
        square(99)
    )
    print(results)

asyncio.run(main())
