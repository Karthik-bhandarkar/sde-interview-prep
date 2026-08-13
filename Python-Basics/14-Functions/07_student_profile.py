"""
Problem: Student Profile

Difficulty: Easy-Medium

Create a function called student_profile.

The function should accept:
- name
- age
- course

It should return a sentence containing all three values.

Example:

student_profile(name="Ravi", age=21, course="Python")

Expected:
Ravi is 21 years old and is studying Python.

Requirements:

- Use three parameters.
- Return the sentence.
- Test the function using keyword arguments.
- Try changing the order of the arguments.

Concepts:
- Multiple parameters
- Keyword arguments
- Function call
- return
"""

def student_profile(name, age, course):
    return f"my name is: {name} and age is {age} also studying {course}"


print(student_profile("shree", 21, "CSE"))