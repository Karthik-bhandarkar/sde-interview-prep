"""
Problem: Student Marks Analysis

Difficulty: Easy-Medium

Given a tuple containing student marks, analyze the marks.

Tasks:
1. Print every mark.
2. Calculate total marks using traversal.
3. Count how many times 85 appears.
4. Find the index of 90.
5. Print the total.

Expected Output:
78
85
90
85
72
85 appears: 2 times
Index of 90: 2
Total: 410
"""

marks = (78, 85, 90, 85, 72)

# Print every mark
for mark in marks:
    print(mark)

# Calculate total
total = 0

for mark in marks:
    total += mark

print("total: ",total)

# Count 85
count_85 = marks.count(85)
print(f'85 appears "{count_85}" times')
# Find index of 90
index_90 = marks.index(90)
print("The index of 90 is : ",index_90)