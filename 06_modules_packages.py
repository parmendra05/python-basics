# Modules and Packages in Python

# Built-in modules
import math
import datetime
import random

# Using math module
print(f"Square root of 16: {math.sqrt(16)}")
print(f"Pi value: {math.pi}")

# Using datetime module
now = datetime.datetime.now()
print(f"Current time: {now}")

# Using random module
print(f"Random number: {random.randint(1, 10)}")
print(f"Random choice: {random.choice(['apple', 'banana', 'orange'])}")

# Import specific functions
from math import pow, ceil
print(f"2 to the power 3: {pow(2, 3)}")
print(f"Ceiling of 4.2: {ceil(4.2)}")

# Import with alias
import datetime as dt
today = dt.date.today()
print(f"Today's date: {today}")

# Creating a simple module (save as my_module.py)
def calculate_area(length, width):
    return length * width

def greet_user(name):
    return f"Welcome, {name}!"

# To use: import my_module
# result = my_module.calculate_area(5, 3)

# Package structure example:
# my_package/
#   __init__.py
#   module1.py
#   module2.py
#   subpackage/
#     __init__.py
#     module3.py