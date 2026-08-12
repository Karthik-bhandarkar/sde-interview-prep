# Dictionaries

A dictionary is an unordered, **mutable** collection of **key-value pairs** in Python. It is Python's implementation of a hash map (or associative array) and is heavily optimized for extremely fast data retrieval.

---

## What is it?

A `dict` associates a unique key with a value. The keys must be of a hashable, immutable type (like strings, numbers, or tuples), while the values can be of any type (including lists or other dictionaries). Starting from Python 3.7, dictionaries maintain insertion order, although they are still primarily accessed by key rather than index.

---

## Why do we use it?

- **Fast Lookups**: Finding a value by its key takes O(1) time on average.
- **Data Mapping**: Perfect for storing relationships (e.g., `user_id` -> `user_data`, `word` -> `frequency_count`).
- **Counting and Frequency**: Commonly used in algorithms to count occurrences of items (Frequency Map pattern).

---

## Syntax

```python
# Creation
user = {
    "name": "Karthik",
    "age": 22,
    "role": "Developer"
}
empty_dict = {}       # Or dict()

# Accessing values
print(user["name"])   # Karthik (Throws KeyError if missing)
print(user.get("age")) # 22 (Returns None if missing)

# Adding / Updating
user["language"] = "Python" # Adds new key-value
user["age"] = 23            # Updates existing key
```

---

## Parameters & Methods

### Common Dictionary Methods

| Method | Description | Complexity |
|---|---|---|
| `.get(k, default)` | Returns value for key `k`, or `default` if not found. | O(1) |
| `.keys()` | Returns a view object of all keys. | O(1) |
| `.values()` | Returns a view object of all values. | O(1) |
| `.items()` | Returns a view object of all `(key, value)` tuple pairs. | O(1) |
| `.pop(k)` | Removes key `k` and returns its value. | O(1) |
| `.update(dict2)` | Updates dictionary with key-value pairs from `dict2`. | O(k) |

---

## Example

```python
# Frequency Map Example (Very common in interviews)
text = "hello world"
char_count = {}

for char in text:
    if char != " ":
        # If char exists, increment it; otherwise set to 1
        char_count[char] = char_count.get(char, 0) + 1

print(char_count)
# Output: {'h': 1, 'e': 1, 'l': 3, 'o': 2, 'w': 1, 'r': 1, 'd': 1}

# Iterating over a dictionary
for key, value in char_count.items():
    print(f"Character {key} appears {value} times")
```

---

## Common Mistakes

```python
# Mistake 1 — Using a mutable type as a key
invalid_dict = {[1, 2]: "value"}  # TypeError: unhashable type: 'list'

# Mistake 2 — Accessing a missing key with brackets
my_dict = {"a": 1}
val = my_dict["b"]  # KeyError! Use my_dict.get("b") to safely return None
```

---

## Interview Notes

- **Time Complexity**: Lookups, insertions, and deletions are **O(1)** on average. This makes dictionaries the most important data structure for optimizing algorithmic time complexity (e.g., Two Sum problem).
- **Iteration**: When you loop over a dictionary (`for x in my_dict:`), you are iterating over its **keys**, not its values! Use `.items()` to get both.
- **Frequency Maps**: Get extremely comfortable with `dict.get(key, 0) + 1` for counting algorithms.
