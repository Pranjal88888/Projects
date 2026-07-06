import asyncio

async def producer(queue):
    for i in range(5):
        await queue.put(i)
        print("Produced", i)

    async def consumer(queue):
        while True:
            item = await queue.get()

            print("Consumed", item)

            queue.task_done()

    async def main():
        queue = asyncio.Queue()

        asyncio.create_task(consumer(queue))
        await producer(queue)

        await queue.join()

    asyncio.run(main())
    