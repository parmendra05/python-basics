# Control Structures in Python

# If-else statements
age = 18
if age >= 18:
    print("Adult")
elif age >= 13:
    print("Teenager")
else:
    print("Child")

# For loops
fruits = ["apple", "banana", "orange"]
for fruit in fruits:
    print(f"I like {fruit}")

# Range loop
for i in range(5):
    print(f"Number: {i}")

# While loop
count = 0
while count < 3:
    print(f"Count: {count}")
    count += 1

# List comprehension
squares = [x**2 for x in range(5)]
print(f"Squares: {squares}")

# Match-case (Python 3.10+)
def check_grade(grade):
    match grade:
        case 'A':
            return "Excellent"
        case 'B':
            return "Good"
        case _:
            return "Needs improvement"

print(check_grade('A'))