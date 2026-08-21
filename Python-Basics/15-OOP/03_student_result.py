"""
Problem 03: Student Result

Difficulty: Easy-Medium

Create a class called Student.

The class should accept:
- name
- marks

The class should have a method called display_result().

The method should check the student's marks:

- If marks are 40 or above, the student has passed.
- If marks are below 40, the student has failed.

Example:

student1 = Student(name="Ravi", marks=75)
student1.display_result()

student2 = Student(name="Anita", marks=32)
student2.display_result()

Expected:

Ravi: Pass
Anita: Fail

Requirements:

- Create a class called Student.
- Use __init__ to initialize the object.
- Use two parameters: name and marks.
- Store name and marks as instance attributes.
- Create a method called display_result().
- Use if/else inside the method.
- Create at least two Student objects.
- Test one passing student and one failing student.
- Display the student's name along with the result.

Concepts:

- Class
- Object
- __init__
- self
- Instance attributes
- Instance methods
- if/else
- Object creation
- Method calling
"""\

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display_result(self):
        if self.marks >= 40:
            print(f"{self.name} is Pass and Gained  {self.marks} marks")
        else:
            print(f"{self.name} is Fail and Gained  {self.marks} marks")

student1 = Student(name="Ravi", marks=75)
student2 = Student(name="Anita", marks=32)

student1.display_result()
student2.display_result()