# built-in time module
import time

# timer decorator
def timer(func):
    def wrapper():
        start = time.time()
        func()
        end = time.time()
        print("Execution time:", end - start, "seconds")
    return wrapper

# function 1
@timer
def function1():
    time.sleep(1)
    print("Function 1 executed")

# function 2
@timer
def function2():
    time.sleep(1)
    print("Function 2 executed")