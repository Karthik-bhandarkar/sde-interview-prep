# Functions

A function is a reusable block of code that performs a specific task. In Python, functions are first-class citizens, meaning they can be passed as arguments, returned from other functions, and assigned to variables.

---

## What is it?

Functions allow you to break your program into smaller, modular, and manageable chunks. As your program grows larger, functions make it more organized and structured. They avoid repetition and make the code reusable.

---

## Why do we use it?

- **Reusability**: Write the logic once and call it multiple times without duplicating code.
- **Readability**: Breaking complex logic into well-named functions makes the code self-documenting.
- **Testability**: It is much easier to test a small, isolated function than a massive block of inline code.
- **Modularity**: Different engineers can work on different functions independently.

---

## Syntax

```python
# Definition
def greet(name: str) -> str:
    """This is a docstring describing the function."""
    return f"Hello, {name}!"

# Calling the function
message = greet("Karthik")
print(message)
```

---

## Types of Arguments

Python functions are incredibly flexible with how they accept arguments:

### 1. Positional Arguments
Passed in the exact order they are defined.
```python
def add(a, b): return a + b
add(2, 3) # a=2, b=3
```

### 2. Keyword Arguments
Passed by explicitly specifying the parameter name (order doesn't matter).
```python
add(b=3, a=2)
```

### 3. Default Arguments
Provide a default value if the caller doesn't pass one.
```python
def greet(name="Guest"):
    print(f"Hello, {name}!")
```
*Warning: Never use a mutable object (like a list `[]` or dict `{}`) as a default argument!*

### 4. *args (Variable length positional arguments)
Allows passing any number of positional arguments (packed into a tuple).
```python
def sum_all(*args):
    return sum(args)
```

### 5. **kwargs (Variable length keyword arguments)
Allows passing any number of keyword arguments (packed into a dictionary).
```python
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")
```

---

## Scope & The `return` Statement

- **Local Scope**: Variables created inside a function belong to the local scope of that function and cannot be accessed outside it.
- **Global Scope**: Variables created in the main body of the script are global and can be read inside a function (but to modify them, you must use the `global` keyword).
- **Return Value**: A function can return any object using the `return` keyword. If there is no `return` statement, the function implicitly returns `None`.

---

## Example

```python
# A complete function example
def calculate_stats(numbers: list[int]) -> dict:
    if not numbers:
        return {"min": None, "max": None, "avg": None}
    
    return {
        "min": min(numbers),
        "max": max(numbers),
        "avg": sum(numbers) / len(numbers)
    }

stats = calculate_stats([10, 20, 30, 40, 50])
print(stats) # {'min': 10, 'max': 50, 'avg': 30.0}
```

---

## Interview Notes

- **Type Hinting**: Always use type hints in interviews (`def func(nums: list[int]) -> int:`). It shows you write production-grade code.
- **Docstrings**: Briefly document what your function does, its parameters, and its return value.
- **Helper Functions**: Don't be afraid to break a complex algorithmic problem down by writing a smaller "helper" function. It shows good software engineering practices.
- **Lambdas**: Anonymous, one-line functions (`lambda x: x * 2`). Extremely common in interviews for custom sorting: `my_list.sort(key=lambda x: x[1])`.
