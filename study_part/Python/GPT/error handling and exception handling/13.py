import asyncio
import logging 

logging.basicConfig(level=logging.INFO)

async def process_user(user_id):
    try:
        print(f"Processing {user_id}")

        await asyncio.sleep(1)

        if user_id==3:
            raise ValueError("Invalid user")

        return user_id

    except ValueError as e:
        logging.error(
            f"User {user_id}: {e}"
        )
        return None

async def main():
    results = await asyncio.gather(
        *(process_user(i)
        for i in range(5))
    )
    print(results)

asyncio.run(main())
