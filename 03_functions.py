# Functions in Python

# Basic function
def greet(name):
    return f"Hello, {name}!"

# Function with default parameter
def add(a, b=0):
    return a + b

# Function with multiple return values
def get_name_age():
    return "John", 25

# Lambda function (anonymous)
multiply = lambda x, y: x * y

# Function with *args and **kwargs
def flexible_function(*args, **kwargs):
    print(f"Args: {args}")
    print(f"Kwargs: {kwargs}")

# Examples
print(greet("Alice"))
print(add(5, 3))
print(add(5))

name, age = get_name_age()
print(f"Name: {name}, Age: {age}")

print(multiply(4, 5))

flexible_function(1, 2, 3, name="Bob", age=30)

# Decorator example
def my_decorator(func):
    def wrapper():
        print("Before function")
        func()
        print("After function")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

say_hello()