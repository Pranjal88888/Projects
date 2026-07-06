import asyncio

async def risky():
    await asyncio.sleep(3)
    raise ValueError("Something went wrong")

async def main():
    try:
        await risky()
    except Exception as e:
        print("Caught: ",e)

asyncio.run(main())
