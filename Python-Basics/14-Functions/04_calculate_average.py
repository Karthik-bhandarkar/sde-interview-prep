"""
Problem: Calculate Student Average

Difficulty: Easy-Medium

You are given the total marks and the number of subjects.

Create a function that calculates and returns the average.

Requirements:

- The function must receive the required information through parameters.
- The function must return the calculated average.
- Do not print from inside the function.
- Call the function from the main program.
- Print the returned result outside the function.

Example:

Total marks: 410
Number of subjects: 5

Expected result:
82.0

Concepts:

- Function
- Multiple parameters
- Arguments
- return
- Function call
"""

def avg_marks(marks, Subject):
    avg= marks/Subject
    return avg

marks = 620
subject = 6

print(avg_marks(marks, subject))