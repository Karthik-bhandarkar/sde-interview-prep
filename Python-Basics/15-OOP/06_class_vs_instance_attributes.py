"""
Problem 06: Class vs Instance Attributes

Difficulty: Easy-Medium

Create a class called Employee.

The class should have a class attribute:
- company

The class should accept:
- name
- salary

Store name and salary as instance attributes.

Create two Employee objects.

Both employees should initially belong to the same company.

Then change the company only for the first employee.

Finally, display the company, name, and salary of both employees.

Example:

employee1 = Employee(name="Ravi", salary=30000)
employee2 = Employee(name="Anita", salary=40000)

employee1.company = "XYZ Technologies"

Expected:

Employee 1:
Name: Ravi
Salary: 30000
Company: XYZ Technologies

Employee 2:
Name: Anita
Salary: 40000
Company: ABC Technologies

Requirements:

- Create a class called Employee.
- Create a class attribute called company.
- Set the initial company to "ABC Technologies".
- Use __init__ to initialize name and salary.
- Store name and salary as instance attributes.
- Create two Employee objects.
- Change company only for employee1.
- Display the details of both employees.
- Demonstrate the difference between a class attribute and an instance attribute.

Concepts:

- Class
- Object
- Class attributes
- Instance attributes
- __init__
- self
- Object-specific attributes
- Attribute lookup
"""


class Employee:
    # Class attribute
    company = "ABC Technologies"

    def __init__(self, name, salary):
        # Instance attributes
        self.name = name
        self.salary = salary


# Create objects
employee1 = Employee("Ravi", 30000)
employee2 = Employee("Anita", 40000)


# Change company only for employee1
employee1.company = "XYZ Technologies"


# Display employee1 details
print("Employee 1:")
print("Name:", employee1.name)
print("Salary:", employee1.salary)
print("Company:", employee1.company)


print()


# Display employee2 details
print("Employee 2:")
print("Name:", employee2.name)
print("Salary:", employee2.salary)
print("Company:", employee2.company)