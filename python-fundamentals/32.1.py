# function without parameter
def message():
    print("hope you are doing well!")
message()

# function with parameter
def hello(name):
    print("hello! " + name)
hello("abc")

# function with return value
def add(a, b):
    return a+b
print("addition: ", add(7,8))

# function with default parameter
def greet(msg="good morning"):
    print("hello! " + msg)
greet()
greet("good afternoon")

# function with variable number of arguments
def mul(*args):
    n = 1
    for i in args:
        n *= i
    return n
print("multiplication: ", mul(5,6,7,8))

# function with keyword arguments
def info(name, age):
    print("name: ", name, ", age: ", age)
info(name="xyz", age=19)

# function with variable number of keyword arguments
def desc(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)
desc(item_name="laptop", description="lightweight", price=50000)

# nested functions
def function1():
    print("This is the outer function.")
    def function2():
        print("This is the inner function.")
    function2() # if this function isn't called, then it won't be executed
function1()

# lambda function
list1 = [1,5,4,6,8,11,3,12]
list2 = list(filter(lambda x: (x%2==0), list1))
print("even numbers:", list2)