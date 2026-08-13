"""
Problem: Student Statistics

Difficulty: Medium

Given a list of marks, create a function that calculates:

1. Total marks
2. Average marks

The function should return BOTH values.

Example:

marks = [80, 90, 70, 60, 100]

Expected:
Total = 400
Average = 80.0

Requirements:

- Use a function.
- Use a loop to calculate the total.
- Calculate the average.
- Return both total and average.
- Do not print inside the function.

Concepts:
- Function
- Parameter
- for loop
- Accumulator
- Multiple return values
"""

marks = [80, 90, 70, 60, 100]


def student(marks):
    total = 0

    for i in marks:
        total += i

    avg = total / len(marks)

    return total, avg

print(student(marks))
