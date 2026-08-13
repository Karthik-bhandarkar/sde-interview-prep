"""
Problem: Count Frequency of Numbers

Difficulty: Medium

Given a list containing repeated numbers, use a dictionary
to count how many times each number appears.

Tasks:

1. Create an empty dictionary called frequency.
2. Traverse the numbers list using a for loop.
3. Check whether the current number already exists in frequency.
4. If it exists, increase its count by 1.
5. If it does not exist, add it with a count of 1.
6. Print the complete frequency dictionary.
7. Print how many times 10 appears.

Expected Output:

Frequency: {10: 3, 20: 2, 30: 1, 40: 1}
10 appears: 3 times

Concepts:

- Dictionary
- Key-value pairs
- for loop
- in operator
- Dictionary update
- Frequency counting
"""

numbers = [10, 20, 10, 30, 20, 10, 40]

frequency = {}

for n in numbers:
    if n in frequency:
        frequency[n] += 1
    else:
        frequency[n] = 1

print("complete Frequency of dicitonar is :" ,frequency)
print(f"10 appear {frequency[10]} times")