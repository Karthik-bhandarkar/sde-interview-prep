# Tuples

A tuple is an ordered, **immutable** sequence of items in Python. Once a tuple is created, its elements cannot be changed, added, or removed.

---

## What is it?

A `tuple` is similar to a list, but it uses parentheses `()` instead of square brackets `[]`. Because they are immutable, tuples are more memory-efficient and faster to access than lists.

---

## Why do we use it?

- **Data Integrity**: When you want to ensure that a collection of values remains constant throughout the program.
- **Performance**: Tuples are faster than lists and use less memory.
- **Dictionary Keys**: Since tuples are immutable and hashable, they can be used as keys in dictionaries (unlike lists).
- **Returning Multiple Values**: Functions in Python often return multiple values as a tuple.

---

## Syntax

```python
# Creation
tup = (1, 2, 3)
empty_tuple = ()
single_item = (1,)  # Note the comma! (1) is just an integer

# Without parentheses (Tuple packing)
my_tuple = 1, "hello", 3.14

# Indexing & Slicing
tup[0]       # first element
tup[-1]      # last element
tup[1:3]     # slicing works the same as lists
```

---

## Parameters & Methods

Because tuples are immutable, they do not have methods like `.append()`, `.remove()`, or `.sort()`. They only have two built-in methods:

| Method | Description |
|---|---|
| `.count(x)` | Returns the number of times `x` appears in the tuple — O(n) |
| `.index(x)` | Returns the first index of `x`; raises `ValueError` if not found — O(n) |

### Built-in functions on tuples

| Function | Description |
|---|---|
| `len(tup)` | Number of elements — O(1) |
| `sum(tup)` | Sum of numeric elements |
| `min(tup)` / `max(tup)` | Minimum / maximum element |
| `sorted(tup)` | Returns a **new sorted list** (not a tuple) |

---

## Example

```python
# Tuple creation
coordinates = (10, 20)
x, y = coordinates  # Tuple unpacking

print("X:", x)
print("Y:", y)

# Tuple methods
numbers = (1, 2, 3, 2, 4, 2)
print("Count of 2:", numbers.count(2))
print("Index of 3:", numbers.index(3))
```

---

## Common Mistakes

```python
# Mistake 1 — Trying to modify a tuple
tup = (1, 2, 3)
tup[0] = 99      # TypeError: 'tuple' object does not support item assignment

# Mistake 2 — Creating a single-element tuple without a comma
wrong = (5)      # This is an integer
correct = (5,)   # This is a tuple
```

---

## Interview Notes

- **Mutability**: Lists are mutable, tuples are immutable. This is the most common interview question regarding tuples.
- **Memory**: Tuples are slightly more memory-efficient than lists.
- **Unpacking**: `a, b = (1, 2)` is a highly Pythonic way to assign multiple variables or swap variables (`a, b = b, a`).
