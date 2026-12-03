import asyncio
import time


async def task_a():
    print("Task A started")

    await asyncio.sleep(3)

    print("Task A completed")


async def task_b():
    print("Task B started")

    await asyncio.sleep(2)

    print("Task B completed")


async def task_c():
    print("Task C started")

    await asyncio.sleep(1)

    print("Task C completed")


async def main():
    start_time = time.time()

    await asyncio.gather(
        task_a(),
        task_b(),
        task_c()
    )

    end_time = time.time()

    print("Total time:", end_time - start_time)


asyncio.run(main())