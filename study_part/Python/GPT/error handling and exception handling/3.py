import asyncio

async def connect():
    print("Opening connection")

    try:
        await asyncio.sleep(2)
        raise RuntimeError("Connection Failed")

    finally:
        print("Closing connection")

async def main():
    try:
        await connect()
    except RuntimeError as e:
        print(e)

asyncio.run(main())
