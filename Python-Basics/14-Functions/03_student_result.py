"""
Problem: Student Result

Difficulty: Easy-Medium

A student's marks are given below:

marks = [78, 85, 92, 67, 88]

Create a reusable solution that calculates the student's
total marks and gives the result back to the main program.

Requirements:

- The calculation should happen inside a function.
- The final total should be returned, not printed from inside
  the function.
- The main program should display the returned total.

Expected Output:

Total marks: 410

Concepts:

- Function
- Parameter
- Argument
- for loop
- Accumulator
- return
- Function call
"""

marks = [78, 85, 92, 67, 88]


def calculate_total(marks):
    total = 0

    for mark in marks:
        total += mark

    return total



# Test Case 1
marks = [78, 85, 92, 67, 88]
print(calculate_total(marks))

# Test Case 2
marks = [10, 20, 30]
print(calculate_total(marks))

# Test Case 3
marks = [100, 50, 25, 75]
print(calculate_total(marks))

# Test Case 4
marks = [5]
print(calculate_total(marks))

# Test Case 5
marks = [10, 10, 10, 10]
print(calculate_total(marks))

# Test Case 6
marks = [1, 2, 3, 4, 5]
print(calculate_total(marks))

# Test Case 7
marks = [95, 87, 76, 89, 91]
print(calculate_total(marks))

# Test Case 8
marks = [0, 0, 0, 0]
print(calculate_total(marks))

# Test Case 9
marks = [100]
print(calculate_total(marks))

# Test Case 10
marks = [15, 25, 35, 45, 55]
print(calculate_total(marks))

# Test Case 11
marks = [7, 14, 21, 28]
print(calculate_total(marks))

# Test Case 12
marks = [50, 50, 50, 50, 50]
print(calculate_total(marks))

# Test Case 13
marks = [12, 34, 56, 78, 90]
print(calculate_total(marks))

# Test Case 14
marks = [3, 8, 15, 22, 31]
print(calculate_total(marks))

# Test Case 15
marks = [99, 1, 50, 25, 75]
print(calculate_total(marks))