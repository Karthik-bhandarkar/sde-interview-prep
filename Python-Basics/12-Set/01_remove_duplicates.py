"""
Problem: Remove Duplicate Numbers

Difficulty: Easy-Medium

Given a list containing duplicate numbers, use a set
to remove duplicates and analyze the unique values.

Tasks:

1. Convert the list into a set.
2. Find the number of unique values.
3. Check whether 30 exists.
4. Print all results clearly.
"""

numbers = [10, 20, 10, 30, 20, 40, 30, 50]

# Convert list into set
s = set(numbers)

print(f"1) Converting list {numbers} into set: {s}")

# Find number of unique values
unique_count = len(s)

print("2) Number of Unique Values:", unique_count)

# Check whether 30 exists
is_present = 30 in s

print(f"3) 30 Exists: {is_present}")