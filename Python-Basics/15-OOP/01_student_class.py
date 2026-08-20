"""
Problem: Student Class

Difficulty: Easy

Create a class called Student.

The class should accept:
- name
- age
- course

When a Student object is created, store these three values as
instance attributes.

Create one Student object and print its details.

Example:

student1 = Student(name="Ravi", age=21, course="Python")

Expected:

Name: Ravi
Age: 21
Course: Python

Requirements:

- Create a class called Student.
- Use __init__ to initialize the object.
- Use three parameters: name, age, course.
- Store the values using instance attributes.
- Use self correctly.
- Create at least one Student object.
- Print the student's details.

Concepts:

- Class
- Object
- __init__
- self
- Instance attributes
- Object creation
"""

class Student:
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course


student1 = Student("Ravi", 21, "Python")
student2 = Student("Anita", 22, "Java")

print("NAME:", student1.name)
print("AGE:", student1.age)
print("COURSE:", student1.course)

print(f"Name: {student2.name} Age: {student2.age} Course: {student2.course}")

# Change student1's attributes
student1.age = 25
student1.course = "Java"

print("\nAfter updating student1:")
print("NAME:", student1.name)
print("AGE:", student1.age)
print("COURSE:", student1.course)

print("\nStudent2 remains unchanged:")
print("NAME:", student2.name)
print("AGE:", student2.age)
print("COURSE:", student2.course)