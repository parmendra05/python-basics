# File Handling in Python

# Writing to a file
with open("sample.txt", "w") as file:
    file.write("Hello, World!\n")
    file.write("This is Python file handling.\n")

# Reading from a file
with open("sample.txt", "r") as file:
    content = file.read()
    print("File content:")
    print(content)

# Reading line by line
with open("sample.txt", "r") as file:
    for line in file:
        print(f"Line: {line.strip()}")

# Appending to a file
with open("sample.txt", "a") as file:
    file.write("This line is appended.\n")

# Working with JSON
import json

data = {
    "name": "John",
    "age": 30,
    "city": "New York"
}

# Write JSON
with open("data.json", "w") as file:
    json.dump(data, file, indent=2)

# Read JSON
with open("data.json", "r") as file:
    loaded_data = json.load(file)
    print(f"Loaded data: {loaded_data}")

# Exception handling with files
try:
    with open("nonexistent.txt", "r") as file:
        content = file.read()
except FileNotFoundError:
    print("File not found!")
except Exception as e:
    print(f"Error: {e}")