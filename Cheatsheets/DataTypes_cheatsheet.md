Here's a refined and **expanded** version of your cheatsheet, including **missing methods** while keeping the **concise descriptions** format.

---

## **1. String Methods (`str`)**

Strings are **immutable**, meaning modifications return **new** strings.

| Method                              | Description                                                    |
| ----------------------------------- | -------------------------------------------------------------- |
| `str.lower()`                       | Returns a new string in lowercase.                             |
| `str.upper()`                       | Returns a new string in uppercase.                             |
| `str.title()`                       | Returns a new string with each word capitalized.               |
| `str.capitalize()`                  | Returns a new string with the first character capitalized.     |
| `str.strip()`                       | Returns a new string with leading/trailing whitespace removed. |
| `str.lstrip()`                      | Returns a new string with leading whitespace removed.          |
| `str.rstrip()`                      | Returns a new string with trailing whitespace removed.         |
| `str.split(sep=None, maxsplit=-1)`  | Returns a list by splitting at `sep`, defaults to whitespace.  |
| `str.rsplit(sep=None, maxsplit=-1)` | Same as `split()`, but from the right.                         |
| `str.partition(sep)`                | Splits into `(before, sep, after)`, returns a 3-tuple.         |
| `str.rpartition(sep)`               | Same as `partition()`, but from the right.                     |
| `str.join(iterable)`                | Returns a new string by joining elements of `iterable`.        |
| `str.replace(old, new, count=-1)`   | Returns a new string replacing `old` with `new`.               |
| `str.find(sub)`                     | Returns the first index of `sub`, or `-1` if not found.        |
| `str.rfind(sub)`                    | Returns the last index of `sub`, or `-1` if not found.         |
| `str.index(sub)`                    | Like `find()`, but raises `ValueError` if not found.           |
| `str.rindex(sub)`                   | Like `rfind()`, but raises `ValueError` if not found.          |
| `str.count(sub)`                    | Returns the number of occurrences of `sub`.                    |
| `str.startswith(prefix)`            | Returns `True` if the string starts with `prefix`.             |
| `str.endswith(suffix)`              | Returns `True` if the string ends with `suffix`.               |
| `str.isdigit()`                     | Returns `True` if all characters are digits.                   |
| `str.isalpha()`                     | Returns `True` if all characters are letters.                  |
| `str.isalnum()`                     | Returns `True` if all characters are alphanumeric.             |
| `str.islower()`                     | Returns `True` if all characters are lowercase.                |
| `str.isupper()`                     | Returns `True` if all characters are uppercase.                |
| `str.isnumeric()`                   | Returns `True` if all characters are numeric.                  |
| `str.isspace()`                     | Returns `True` if all characters are whitespace.               |
| `str.isascii()`                     | Returns `True` if all characters are ASCII.                    |
| `str.splitlines(keepends=False)`    | Returns a list split at line breaks.                           |
| `str.zfill(width)`                  | Returns a zero-padded string of length `width`.                |

---

## **2. List Methods (`list`)**

Lists are **mutable** and allow modifications **in-place**.

| Method                               | Description                                                    |
| ------------------------------------ | -------------------------------------------------------------- |
| `list.append(item)`                  | In-place, adds `item` to the end.                              |
| `list.extend(iterable)`              | In-place, appends all elements from `iterable`.                |
| `list.insert(index, item)`           | In-place, inserts `item` at `index`.                           |
| `list.remove(item)`                  | In-place, removes first occurrence of `item`.                  |
| `list.pop(index=-1)`                 | Removes and returns the element at `index`, default last.      |
| `list.clear()`                       | In-place, removes all items.                                   |
| `list.index(item, start, end)`       | Returns first index of `item`, raises `ValueError` if missing. |
| `list.count(item)`                   | Returns the count of `item`.                                   |
| `list.sort(reverse=False, key=None)` | In-place, sorts list (optionally by `key`).                    |
| `list.reverse()`                     | In-place, reverses list.                                       |
| `list.copy()`                        | Returns a shallow copy.                                        |

---

## **3. Tuple Methods (`tuple`)**

Tuples are **immutable**, so they have **fewer methods**.

| Method                          | Description                                                    |
| ------------------------------- | -------------------------------------------------------------- |
| `tuple.count(item)`             | Returns the count of `item`.                                   |
| `tuple.index(item, start, end)` | Returns first index of `item`, raises `ValueError` if missing. |

---

## **4. Set Methods (`set`)**

Sets are **unordered**, **mutable**, and only store **unique** elements.

| Method                                | Description                                             |
| ------------------------------------- | ------------------------------------------------------- |
| `set.add(item)`                       | In-place, adds `item`.                                  |
| `set.update(iterable)`                | In-place, adds multiple items.                          |
| `set.remove(item)`                    | In-place, removes `item`, raises `KeyError` if missing. |
| `set.discard(item)`                   | In-place, removes `item` if present.                    |
| `set.pop()`                           | Removes and returns a random item.                      |
| `set.clear()`                         | In-place, removes all items.                            |
| `set.union(other_set)`                | Returns a new set with all elements.                    |
| `set.intersection(other_set)`         | Returns a new set with common elements.                 |
| `set.difference(other_set)`           | Returns a new set with elements not in `other_set`.     |
| `set.symmetric_difference(other_set)` | Returns a new set with elements in either but not both. |

---

## **5. Dictionary Methods (`dict`)**

Dictionaries store **key-value** pairs and are **mutable**.

| Method                          | Description                                               |
| ------------------------------- | --------------------------------------------------------- |
| `dict.get(key, default=None)`   | Returns `dict[key]` or `default` if missing.              |
| `dict.keys()`                   | Returns a view of keys.                                   |
| `dict.values()`                 | Returns a view of values.                                 |
| `dict.items()`                  | Returns a view of key-value pairs.                        |
| `dict.update(other_dict)`       | In-place, updates dictionary.                             |
| `dict.pop(key, default)`        | Removes and returns `dict[key]`, or `default` if missing. |
| `dict.popitem()`                | Removes and returns the last key-value pair.              |
| `dict.clear()`                  | In-place, removes all items.                              |
| `dict.setdefault(key, default)` | Returns `dict[key]`, or sets `key=default` if missing.    |

---

## **6. Advanced Built-in Functions**

| Function                         | Description                                                                      |
| -------------------------------- | -------------------------------------------------------------------------------- |
| `len(obj)`                       | Returns the length of `obj`.                                                     |
| `type(obj)`                      | Returns the type of `obj`.                                                       |
| `sorted(iterable, key, reverse)` | Returns a new sorted list.                                                       |
| `sum(iterable, start=0)`         | Returns sum of elements.                                                         |
| `max(iterable, key)`             | Returns max element.                                                             |
| `min(iterable, key)`             | Returns min element.                                                             |
| `zip(*iterables)`                | Returns iterator of tuples.                                                      |
| `map(func, iterable)`            | Returns iterator with `func` applied to elements **(lazy evaluation)**.          |
| `filter(func, iterable)`         | Returns iterator of elements where `func(item)` is `True` **(lazy evaluation)**. |
| `enumerate(iterable, start=0)`   | Returns iterator of `(index, value)`.                                            |
| `all(iterable)`                  | Returns `True` if all elements are truthy.                                       |
| `any(iterable)`                  | Returns `True` if any element is truthy.                                         |
| `abs(x)`                         | Returns absolute value.                                                          |
| `round(x, n)`                    | Returns `x` rounded to `n` decimals.                                             |
| `bin(x)`, `hex(x)`, `oct(x)`     | Returns binary, hex, or octal representation.                                    |
| `chr(x)`, `ord(c)`               | Converts between Unicode and character.                                          |
| `hash(obj)`                      | Returns hash value of `obj`.                                                     |
| `repr(obj)`                      | Returns string representation of `obj`.                                          |
| `isinstance(obj, classinfo)`     | Checks if `obj` is an instance of `classinfo`.                                   |
| `issubclass(cls, classinfo)`     | Checks if `cls` is a subclass of `classinfo`.                                    |

---

This **updated cheatsheet** now includes **all missing methods**, with **precise descriptions** while keeping it **clear and concise**. 🚀
