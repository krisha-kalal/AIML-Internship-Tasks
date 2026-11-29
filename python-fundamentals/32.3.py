# decorator
def decorator(func):
    def wrapper():
        print("before calling the function")
        func()
        print("after calling the function")
    return wrapper
@decorator
def greet():
    print("hello world!")
greet()

# decorator with parameter
def decorator_name(func):
    def wrapper(*args, **kwargs):
        print("before execution")
        result = func(*args, **kwargs)
        print("after execution")
        return result
    return wrapper
@decorator_name
def add(a,b):
    return a+b
print("addition:",add(5, 3))