"""
Problem: Count Character Frequency

Difficulty: Medium

Given a string, count how many times each character appears
using a dictionary.

Tasks:

1. Create an empty dictionary called frequency.
2. Traverse the string using a for loop.
3. Check whether the current character already exists.
4. If it exists, increase its count by 1.
5. If it does not exist, add it with a count of 1.
6. Print the complete frequency dictionary.
7. Print how many times the character 'a' appears.

Expected Output:

Frequency: {'b': 1, 'a': 3, 'n': 2}
'a' appears: 3 times

Concepts:

- String traversal
- Dictionary
- Key-value pairs
- for loop
- in operator
- Frequency counting
"""

text = "banana"

frequency = {}

for ch in text:
    if ch in frequency:
        frequency[ch] += 1
    else:
        frequency[ch] = 1

print("Complete frequency of text is:", frequency)

print(f"Character 'a' in text appears {frequency['a']} times")