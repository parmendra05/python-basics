# Classes and Objects in Python

# Basic class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def introduce(self):
        return f"Hi, I'm {self.name} and I'm {self.age} years old"
    
    def have_birthday(self):
        self.age += 1

# Inheritance
class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id
    
    def study(self, subject):
        return f"{self.name} is studying {subject}"

# Class with class variables
class Car:
    wheels = 4  # Class variable
    
    def __init__(self, brand, model):
        self.brand = brand  # Instance variable
        self.model = model

# Examples
person1 = Person("Alice", 25)
print(person1.introduce())

student1 = Student("Bob", 20, "S123")
print(student1.introduce())
print(student1.study("Python"))

car1 = Car("Toyota", "Camry")
print(f"Car: {car1.brand} {car1.model} has {car1.wheels} wheels")