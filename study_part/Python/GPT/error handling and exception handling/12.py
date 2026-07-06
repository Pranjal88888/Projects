import asyncio

async def fetch_data():
    raise ConnectionError("Network error")

async def retry_fetch(retries=3):
    for attempt in range(retries):

        try:
            return await fetch_data()
        except ConnectionError as e:
            print(
                f"Attempt {attempt + 1} failed"
            ) 
            await asyncio.sleep(1)

    raise RuntimeError("All retries failed")

async def main():
    try:
        await retry_fetch()

    except RuntimeError as e:
        print(e)

asyncio.run(main())
