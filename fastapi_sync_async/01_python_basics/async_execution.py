import asyncio

async def task_a():
    print("Task A started")
    await asyncio.sleep(3)
    print("task A completed")

async def task_b():
    print("Task B Started")
    await asyncio.sleep(2)
    print("Task B Completed")

async def main():
    await asyncio.gather(
     task_a(),
     task_b()
    )
asyncio.run(main())

