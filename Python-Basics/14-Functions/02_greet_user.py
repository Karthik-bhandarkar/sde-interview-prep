"""
Problem: Greet User

Difficulty: Easy

Create a function that accepts a person's name
and prints a greeting message.

Tasks:

1. Create a function called greet.
2. Accept the person's name as a parameter.
3. Print "Hello, <name>!" inside the function.
4. Call the function with two different names.

Expected Output:

Hello, Amit!
Hello, Ravi!

Concepts:

- Function
- Parameter
- Argument
- Function call
"""


def calculate_total(marks):

    total = 0

    for mark in marks:

        total += mark

    return total 

result = calculate_total(marks)
print(result)

