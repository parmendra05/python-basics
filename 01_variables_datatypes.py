# Python Variables and Data Types

# Variables (no declaration needed)
name = "John"
age = 25
height = 5.9
is_student = True

# Data Types
print(type(name))      # <class 'str'>
print(type(age))       # <class 'int'>
print(type(height))    # <class 'float'>
print(type(is_student)) # <class 'bool'>

# Lists (arrays)
fruits = ["apple", "banana", "orange"]
numbers = [1, 2, 3, 4, 5]

# Dictionary (key-value pairs)
person = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}

# Tuple (immutable)
coordinates = (10, 20)

print(f"Name: {name}, Age: {age}")
print(f"Fruits: {fruits}")
print(f"Person: {person['name']}")