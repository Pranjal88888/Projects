import asyncio

async def risky():
    await asyncio.sleep(1)
    raise ValueError("Invalid value")

async def main():
    try:
        await risky()
    except ValueError as e:
        print("Caught: ",e)

    asyncio.run(main())
