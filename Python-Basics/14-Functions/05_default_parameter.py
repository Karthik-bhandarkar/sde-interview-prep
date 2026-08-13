"""
Problem: Greeting With Default Name

Difficulty: Easy-Medium

Create a function called greet.

The function should:
- Accept a person's name.
- If a name is provided, greet that person.
- If no name is provided, use "Guest".
- Return the greeting instead of printing it.

Test cases:

1. greet("Ravi")
   Expected: Hello Ravi

2. greet()
   Expected: Hello Guest

Concepts:
- Default parameter
- Function call
- Argument
- return
"""

def greet(name="Guest"):
    return "hello " + name


name = input("Enter your name: ")

if name == "":
    print(greet())
else:
    print(greet(name))