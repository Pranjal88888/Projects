import asyncio
from re import I

async def worker(i):
    if i % 2 == 0:
        return i 

    raise ValueError(f"Bad Value {i}")

async def main():
    results = await asyncio.gather(
        *(worker(i) for i in range(5)),
        return_exceptions=True
    )

    for results in results:
        if isinstance(results, Exception):
            print("Failed :", results)
        else:
            print("Success: ", results)

asyncio.run(main())        
