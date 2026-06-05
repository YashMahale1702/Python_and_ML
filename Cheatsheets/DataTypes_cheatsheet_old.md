Sure! Here’s a **cheatsheet** summarizing common methods for the most frequently used data types in Python: `str`, `list`, `tuple`, `set`, and `dict`.

### 1. **String Methods (`str`)**
Strings are immutable in Python, and they come with a variety of methods to manipulate or query text.

| Method                           | Description |
|----------------------------------|-------------|
| `str.lower()`                    | Converts all characters to lowercase |
| `str.upper()`                    | Converts all characters to uppercase |
| `str.title()`                    | Converts the first character of each word to uppercase |
| `str.capitalize()`               | Capitalizes the first character of the string |
| `str.strip()`                    | Removes leading and trailing whitespace |
| `str.split(sep=None)`            | Splits the string into a list at each separator (`sep`), defaults to whitespace |
| `str.join(iterable)`             | Joins a list/tuple of strings with the string as a separator |
| `str.replace(old, new)`          | Replaces all occurrences of `old` with `new` |
| `str.find(sub)`                  | Returns the lowest index where substring `sub` is found, returns `-1` if not found |
| `str.rfind(sub)`                 | Returns the highest index where substring `sub` is found, returns `-1` if not found |
| `str.startswith(prefix)`         | Checks if the string starts with the specified prefix |
| `str.endswith(suffix)`           | Checks if the string ends with the specified suffix |
| `str.count(sub)`                 | Returns the number of non-overlapping occurrences of substring `sub` |
| `str.isdigit()`                  | Returns `True` if all characters in the string are digits |
| `str.isalpha()`                  | Returns `True` if all characters are alphabetic |
| `str.isalnum()`                  | Returns `True` if all characters are alphanumeric |
| `str.islower()`                  | Returns `True` if all characters are lowercase |
| `str.isupper()`                  | Returns `True` if all characters are uppercase |
| `str.splitlines()`               | Splits string at line breaks and returns a list of lines |

---

### 2. **List Methods (`list`)**
Lists are mutable, ordered collections, and they come with a variety of methods to manipulate or query them.

| Method                           | Description |
|----------------------------------|-------------|
| `list.append(item)`              | Adds `item` to the end of the list |
| `list.extend(iterable)`          | Extends the list by appending all elements from the iterable |
| `list.insert(index, item)`       | Inserts `item` at the specified index |
| `list.remove(item)`              | Removes the first occurrence of `item` from the list |
| `list.pop(index=-1)`             | Removes and returns the item at the specified index (default is the last item) |
| `list.clear()`                   | Removes all items from the list |
| `list.index(item)`               | Returns the index of the first occurrence of `item` |
| `list.count(item)`               | Returns the number of occurrences of `item` in the list |
| `list.sort(reverse=False)`       | Sorts the list in ascending order by default (set `reverse=True` for descending) |
| `list.reverse()`                 | Reverses the elements of the list in place |
| `list.copy()`                    | Returns a shallow copy of the list |
| `list.__contains__(item)`        | Checks if `item` is in the list (`in` operator) |
| `list.insert(index, item)`       | Insert an element at the specified index |

---

### 3. **Tuple Methods (`tuple`)**
Tuples are immutable ordered collections. They have fewer methods compared to lists, as they cannot be modified once created.

| Method                           | Description |
|----------------------------------|-------------|
| `tuple.count(item)`              | Returns the number of occurrences of `item` in the tuple |
| `tuple.index(item)`              | Returns the index of the first occurrence of `item` in the tuple |

---

### 4. **Set Methods (`set`)**
Sets are unordered collections of unique elements. They do not allow duplicates and are mutable.

| Method                           | Description |
|----------------------------------|-------------|
| `set.add(item)`                  | Adds `item` to the set |
| `set.update(iterable)`           | Adds all elements from the iterable to the set |
| `set.remove(item)`               | Removes `item` from the set, raises a KeyError if not found |
| `set.discard(item)`              | Removes `item` from the set if present, does nothing if absent |
| `set.pop()`                      | Removes and returns an arbitrary element from the set |
| `set.clear()`                    | Removes all elements from the set |
| `set.copy()`                     | Returns a shallow copy of the set |
| `set.union(other_set)`           | Returns a set containing all elements from both sets |
| `set.intersection(other_set)`    | Returns a set with elements common to both sets |
| `set.difference(other_set)`      | Returns a set with elements in the first set but not in the second |
| `set.symmetric_difference(other_set)` | Returns a set with elements in either of the sets, but not both |
| `set.__contains__(item)`         | Checks if `item` is in the set (`in` operator) |

---

### 5. **Dictionary Methods (`dict`)**
Dictionaries are mutable collections of key-value pairs, and they provide various methods for interacting with them.

| Method                           | Description |
|----------------------------------|-------------|
| `dict.get(key, default=None)`    | Returns the value for `key` if present, else `default` |
| `dict.keys()`                    | Returns a view object displaying a list of all keys in the dictionary |
| `dict.values()`                  | Returns a view object displaying a list of all values in the dictionary |
| `dict.items()`                   | Returns a view object displaying a list of tuples (key, value) |
| `dict.update(other_dict)`        | Updates the dictionary with key-value pairs from `other_dict` |
| `dict.pop(key)`                  | Removes and returns the value for `key`, raises KeyError if not found |
| `dict.popitem()`                 | Removes and returns an arbitrary (key, value) pair |
| `dict.clear()`                   | Removes all key-value pairs from the dictionary |
| `dict.__contains__(key)`         | Checks if `key` is in the dictionary (`in` operator) |
| `dict.setdefault(key, default)`  | Returns the value of `key`, and if `key` doesn't exist, inserts `key` with `default` |

---

### Common Operations Across Types

| Operation          | `str`        | `list`      | `tuple`      | `set`        | `dict`          |
|--------------------|--------------|-------------|--------------|-------------|-----------------|
| Length (`len()`)    | Returns the number of characters | Returns the number of elements | Returns the number of elements | Returns the number of elements | Returns the number of key-value pairs |
| Membership (`in`)   | Checks if a substring is present | Checks if an element is in the list | Checks if an element is in the tuple | Checks if an element is in the set | Checks if a key is in the dictionary |
| Indexing           | `str[index]`  | `list[index]`| `tuple[index]` | Sets don't support indexing | `dict[key]` (for values) |
| Slicing            | `str[start:end]` | `list[start:end]` | `tuple[start:end]` | Sets don't support slicing | Not applicable for dicts |

---

This cheatsheet covers common methods and operations for the primary built-in Python collections (`str`, `list`, `tuple`, `set`, `dict`). These methods should help you manipulate and query these data structures effectively.