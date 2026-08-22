"""
Problem 05: Employee Salary

Difficulty: Medium

Create a class called Employee.

The class should accept:
- name
- salary

The class should have two methods:
- give_raise()
- display_salary()

The give_raise() method should accept a percentage and increase
the employee's salary by that percentage.

The display_salary() method should print the employee's name
and current salary.

Example:

employee1 = Employee(name="Ravi", salary=30000)

employee1.display_salary()
employee1.give_raise(10)
employee1.display_salary()

Expected:

Ravi's salary: 30000
New salary of Ravi is: 33000
Ravi's salary: 33000

Requirements:

- Create a class called Employee.
- Use __init__ to initialize name and salary.
- Store name and salary as instance attributes.
- Create a give_raise() method.
- The method should accept a percentage.
- Calculate the raise using the current salary.
- Update the employee's salary.
- Create a display_salary() method.
- Display the employee's name and current salary.
- Create at least two Employee objects.
- Give different raises to the employees.
- Display the salary before and after the raise.

Concepts:

- Class
- Object
- __init__
- self
- Instance attributes
- Instance methods
- Parameters
- Arithmetic operations
- Updating instance attributes
"""


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def give_raise(self, percentage):
        raise_salary = self.salary * percentage / 100
        self.salary += raise_salary
        print(f"New salary of {self.name} is: {self.salary}")

    def display_salary(self):
        print(f"Employee name: {self.name}")
        print(f"Current salary: {self.salary}")


# Employee 1
employee1 = Employee("Shree", 30000)

employee1.display_salary()
employee1.give_raise(5)
employee1.display_salary()


print()


# Employee 2
employee2 = Employee("Anita", 40000)

employee2.display_salary()
employee2.give_raise(10)
employee2.display_salary()