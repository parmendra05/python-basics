# Error Handling in Python

# Basic try-except
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")

# Multiple exceptions
try:
    number = int(input("Enter a number: "))
    result = 10 / number
except ValueError:
    print("Invalid input! Please enter a number.")
except ZeroDivisionError:
    print("Cannot divide by zero!")

# Generic exception handling
try:
    risky_operation = int("abc")
except Exception as e:
    print(f"An error occurred: {e}")

# Try-except-else-finally
try:
    file = open("test.txt", "r")
except FileNotFoundError:
    print("File not found!")
else:
    print("File opened successfully")
    content = file.read()
finally:
    print("This always executes")
    if 'file' in locals():
        file.close()

# Raising custom exceptions
def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    if age > 150:
        raise ValueError("Age seems unrealistic")
    return True

try:
    validate_age(-5)
except ValueError as e:
    print(f"Validation error: {e}")

# Custom exception class
class CustomError(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)

try:
    raise CustomError("This is a custom error")
except CustomError as e:
    print(f"Custom error caught: {e.message}")