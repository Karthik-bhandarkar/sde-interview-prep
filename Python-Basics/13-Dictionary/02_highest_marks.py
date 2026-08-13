"""
Problem: Find the Top Scorer

Difficulty: Medium

Given a dictionary containing student names and their marks,
find the student who scored the highest marks.

Tasks:
1. Display all students and marks.
2. Find the highest marks without using max().
3. Find the student with the highest marks.
4. Print the final result clearly.
5. Use a for loop.
"""

marks = {
    "Amit": 78,
    "Ravi": 92,
    "Shree": 85,
    "Anil": 88,
    "Rahul": 95
}

for key, values in marks.items():
    print(key, values)

highest = list(marks.values())[0]
top_student = list(marks.keys())[0]

for key, values in marks.items():
    if values > highest:
        highest = values
        top_student = key

print("highest marks is:", highest)
print("student with highest mark is:", top_student)