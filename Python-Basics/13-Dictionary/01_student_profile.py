"""
Problem: Student Profile Analysis

Difficulty: Easy-Medium

Given a student's information in a dictionary, manage
and analyze the student's profile.

Tasks:
1. Access and print the student's name.
2. Update marks from 85 to 90.
3. Add the student's city.
4. Check whether "age" exists.
5. Traverse the dictionary and print every key and value.
"""

student = {
    "name": "Shree",
    "age": 20,
    "marks": 85
}

# Task 1: Access student's name
print("Student Name:", student["name"])

# Task 2: Update marks
student["marks"] = 90
print("Updated Marks:", student["marks"])

# Task 3: Add city
student["city"] = "Bangalore"
print("City:", student["city"])

# Task 4: Check whether age exists
print("Age exists:", "age" in student)

# Task 5: Traverse dictionary
for key, value in student.items():
    print(key, ":", value)