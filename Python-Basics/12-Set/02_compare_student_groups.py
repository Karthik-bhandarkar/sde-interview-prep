"""
Problem: Compare Student Groups

Difficulty: Medium

Given two sets of students, compare their participation
using set operations.

Tasks:
1. Find all students.
2. Find students in both groups.
3. Find students only in Python.
4. Find students only in Java.
5. Print all results clearly.

Concepts:
- Union
- Intersection
- Difference
"""

python_group = {"Amit", "Ravi", "Shree", "Anil"}

java_group = {"Ravi", "Shree", "Rahul", "Anil", "Vijay"}

# Find all students
all_students = python_group | java_group

# Find students in both groups
both_groups = python_group & java_group

# Find students only in Python
only_python = python_group - java_group

# Find students only in Java
only_java = java_group - python_group

# Print the results
print(f"All students: {all_students}")
print(f"Students in both Python and Java: {both_groups}")
print(f"Students only in Python: {only_python}")
print(f"Students only in Java: {only_java}")