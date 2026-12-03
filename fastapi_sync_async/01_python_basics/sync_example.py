import time


def task_a():
    print("Task A started")
    time.sleep(3)
    print("Task A completed")


def task_b():
    print("Task B started")
    time.sleep(2)
    print("Task B completed")


def task_c():
    print("Task C started")
    time.sleep(1)
    print("Task C completed")


start_time = time.time()

task_a()
task_b()
task_c()

end_time = time.time()

print("Total time:", end_time - start_time)