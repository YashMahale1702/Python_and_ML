# **📌 SQLite3 Cheatsheet (Python + SQL) 🚀**

SQLite3 is a lightweight database included in Python’s standard library. Below is a quick **cheatsheet** for using **SQLite in Python** (`sqlite3`).

---

## **🔹 1. Import & Connect to a Database**

```python
import sqlite3

# Connect to database (creates file if not exists)
conn = sqlite3.connect("my_database.db")

# Create a cursor object
cur = conn.cursor()
```

✅ **Use `:memory:` instead of a filename for an in-memory database.**

---

## **🔹 2. Creating Tables**

```python
cur.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    city TEXT
)
""")
conn.commit()  # Save changes
```

✅ **Use `AUTOINCREMENT` for auto-increasing ID.**

---

## **🔹 3. Inserting Data**

```python
cur.execute("INSERT INTO users (name, age, city) VALUES (?, ?, ?)", ("Alice", 25, "New York"))
conn.commit()
```

✅ **Use `?` placeholders to prevent SQL injection.**

📌 **Insert multiple rows:**

```python
data = [("Bob", 30, "Chicago"), ("Charlie", 22, "Los Angeles")]
cur.executemany("INSERT INTO users (name, age, city) VALUES (?, ?, ?)", data)
conn.commit()
```

---

## **🔹 4. Fetching Data**

```python
cur.execute("SELECT * FROM users")
rows = cur.fetchall()  # Fetch all rows
for row in rows:
    print(row)
```

✅ **Use `fetchone()` to get a single row, `fetchmany(n)` for `n` rows.**

📌 **Selecting with conditions:**

```python
cur.execute("SELECT name, age FROM users WHERE city = ?", ("New York",))
print(cur.fetchall())
```

---

## **🔹 5. Updating Data**

```python
cur.execute("UPDATE users SET age = ? WHERE name = ?", (26, "Alice"))
conn.commit()
```

✅ **Always `commit()` after modifying data.**

---

## **🔹 6. Deleting Data**

```python
cur.execute("DELETE FROM users WHERE name = ?", ("Charlie",))
conn.commit()
```

✅ **Be careful! `DELETE` is permanent.**

📌 **Delete all rows:**

```python
cur.execute("DELETE FROM users")  # But keeps the table structure
conn.commit()
```

---

## **🔹 7. Using `with` Statement (Auto Close)**

```python
with sqlite3.connect("my_database.db") as conn:
    cur = conn.cursor()
    cur.execute("SELECT * FROM users")
    print(cur.fetchall())  # Auto-commits & closes connection
```

✅ **Automatically handles closing the connection.**

---

## **🔹 8. Dropping a Table**

```python
cur.execute("DROP TABLE IF EXISTS users")
conn.commit()
```

✅ **Use `IF EXISTS` to avoid errors if the table doesn’t exist.**

---

## **🔹 9. Using Row Factory (Access Columns by Name)**

```python
conn.row_factory = sqlite3.Row
cur = conn.cursor()
cur.execute("SELECT * FROM users")
row = cur.fetchone()
print(row["name"], row["age"])  # Access by column name
```

✅ **Useful when working with many columns.**

---

## **🔹 10. Closing the Connection**

```python
cur.close()
conn.close()
```

✅ **Always close the connection when done!**

---

## **📌 Summary Table of Commands**

| Task             | SQL Query                                                             |
| ---------------- | --------------------------------------------------------------------- |
| **Create Table** | `CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, age INTEGER)` |
| **Insert Data**  | `INSERT INTO users (name, age) VALUES (?, ?)`                         |
| **Select Data**  | `SELECT * FROM users`                                                 |
| **Filter Data**  | `SELECT * FROM users WHERE age > ?`                                   |
| **Update Data**  | `UPDATE users SET age = ? WHERE name = ?`                             |
| **Delete Data**  | `DELETE FROM users WHERE name = ?`                                    |
| **Drop Table**   | `DROP TABLE IF EXISTS users`                                          |

---

### **🚀 Final Tips**

- **Use `?` placeholders** for safe parameterized queries.
- **Always `commit()`** after `INSERT`, `UPDATE`, or `DELETE`.
- **Use `fetchall()` or `fetchone()`** to retrieve data.
- **Close the connection** with `conn.close()` when done.

Would you like example queries for **joins, transactions, or indexing**? 🚀
