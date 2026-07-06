import asyncio

async def divide(a, b):
    return a//b

async def main():
    try:
        result=await divide(10, 9)
        print(result)
    except ZeroDivisionError as e:
        print("Error: ", e)

asyncio.run(main())
