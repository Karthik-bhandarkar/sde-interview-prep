"""
Problem: Find Largest Mark and Its Position

Difficulty: Medium

Problem Statement:
Given a tuple containing student marks, find the largest mark
and the index at which it occurs.

Tasks:
1. Traverse the tuple.
2. Find the largest mark.
3. Find the index of the largest mark.
4. Store the largest mark and its index together in a tuple.
5. Use tuple unpacking to separate the mark and index.
6. Print the result clearly.

Example:
Input:
(78, 85, 90, 85, 72, 95, 88)

Output:
Largest Mark: 95
Index: 5

Concepts Used:
- Tuple
- enumerate()
- Direct Traversal
- Maximum Pattern
- Tuple Creation
- Tuple Unpacking
"""

marks = (78, 85, 90, 85, 72, 95, 88)

largest = marks[0]
largest_index = 0

for index, mark in enumerate(marks):
    if mark > largest:
        largest = mark
        largest_index = index

result = (largest, largest_index)

largest_mark, index = result

print(f"Largest Mark: {largest_mark}")
print(f"Index: {index}")