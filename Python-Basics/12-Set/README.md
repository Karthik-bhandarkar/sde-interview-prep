# Sets

A set is an unordered, **mutable** collection of **unique** elements in Python. Sets are highly optimized for fast membership testing (checking if an item exists) and mathematical set operations.

---

## What is it?

A `set` is similar to a mathematical set. It uses curly braces `{}` or the built-in `set()` function. Internally, a set is implemented using a hash table, which is why all elements within a set must be hashable (immutable), such as integers, strings, or tuples. You cannot put lists or dictionaries inside a set.

---

## Why do we use it?

- **Removing Duplicates**: The most common use case is instantly removing duplicate values from a list.
- **Fast Lookups**: Checking `if item in my_set` takes O(1) time, compared to O(n) for a list.
- **Mathematical Operations**: Quickly performing unions, intersections, differences, and symmetric differences between collections of data.

---

## Syntax

```python
# Creation
my_set = {1, 2, 3, 4}
empty_set = set()      # Note: {} creates an empty dictionary, NOT an empty set!

# Removing duplicates from a list
numbers = [1, 2, 2, 3, 3, 4]
unique_numbers = set(numbers)  # {1, 2, 3, 4}
```

---

## Parameters & Methods

### Common Set Methods

| Method | Description | Complexity |
|---|---|---|
| `.add(x)` | Adds `x` to the set. If it already exists, does nothing. | O(1) |
| `.remove(x)` | Removes `x` from the set. Raises `KeyError` if `x` is not found. | O(1) |
| `.discard(x)` | Removes `x` from the set. Does **not** raise an error if `x` is not found. | O(1) |
| `.pop()` | Removes and returns an arbitrary element. | O(1) |
| `.clear()` | Removes all elements from the set. | O(1) |

### Mathematical Operations

| Operation | Operator | Method | Description |
|---|---|---|---|
| Union | `A \| B` | `A.union(B)` | Elements in A, B, or both |
| Intersection | `A & B` | `A.intersection(B)` | Elements present in both A and B |
| Difference | `A - B` | `A.difference(B)` | Elements in A but not in B |
| Symmetric Diff | `A ^ B` | `A.symmetric_difference(B)` | Elements in A or B, but not both |

---

## Example

```python
# Creating sets
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

# Fast membership testing
print(3 in set_a)  # True (O(1) time complexity)

# Mathematical Operations
print("Union:", set_a | set_b)                  # {1, 2, 3, 4, 5, 6}
print("Intersection:", set_a & set_b)           # {3, 4}
print("Difference (A - B):", set_a - set_b)     # {1, 2}
```

---

## Common Mistakes

```python
# Mistake 1 — Creating an empty set incorrectly
wrong_empty = {}       # This creates a dictionary!
correct_empty = set()  # This is an empty set

# Mistake 2 — Putting mutable items in a set
# Sets can only contain hashable (immutable) items.
my_set = {1, 2, [3, 4]}  # TypeError: unhashable type: 'list'
```

---

## Interview Notes

- **Time Complexity**: The most crucial interview fact is that lookups (`in`), additions (`.add()`), and deletions (`.remove()`) in a set are **O(1)** on average.
- **Deduplication**: If an interview problem asks you to count unique items or return a list of unique elements, immediately think of using a `set()`.
- **Order**: Sets are unordered. Do not expect elements to remain in the order you inserted them, and you cannot access elements by index (`my_set[0]` will throw an error).
