# **Python File Operations Cheatsheet (Excel & JSON)** 📂

This cheatsheet covers the **most commonly used** file operations for **Excel (Pandas & OpenPyXL)** and **JSON (Built-in & Pandas)**.

---

## **1. JSON File Operations (`json` Module & Pandas)**

### **Reading a JSON File**

```python
import json

# Load JSON from a file
with open("data.json", "r") as f:
    data = json.load(f)  # Returns a dictionary
```

```python
import pandas as pd

# Read JSON as DataFrame
df = pd.read_json("data.json")
```

### **Writing to a JSON File**

```python
# Write dictionary to JSON file
with open("output.json", "w") as f:
    json.dump(data, f, indent=4)  # `indent=4` for pretty formatting
```

```python
# Write DataFrame to JSON
df.to_json("output.json", orient="records", indent=4)
```

---

## **2. Excel File Operations (`pandas` & `openpyxl`)**

### **Reading an Excel File**

```python
import pandas as pd

# Read entire Excel file
df = pd.read_excel("data.xlsx", sheet_name="Sheet1")

# Read specific columns
df = pd.read_excel("data.xlsx", usecols=["A", "C"])  # Column names or index
```

### **Writing to an Excel File**

```python
# Write DataFrame to Excel
df.to_excel("output.xlsx", index=False)
```

### **Appending Data to an Existing Excel File**

```python
from openpyxl import load_workbook

# Load existing file and append data
with pd.ExcelWriter("data.xlsx", mode="a", engine="openpyxl", if_sheet_exists="overlay") as writer:
    df.to_excel(writer, sheet_name="Sheet1", index=False, startrow=writer.sheets["Sheet1"].max_row)
```

### **Working with Multiple Sheets**

```python
# Read all sheets into a dictionary of DataFrames
dfs = pd.read_excel("data.xlsx", sheet_name=None)

# Write multiple sheets
with pd.ExcelWriter("output.xlsx") as writer:
    df1.to_excel(writer, sheet_name="Sheet1", index=False)
    df2.to_excel(writer, sheet_name="Sheet2", index=False)
```

---

## **3. Common Operations for JSON & Excel**

| Operation                 | JSON (`json` Module)         | Excel (`pandas`)                                 |
| ------------------------- | ---------------------------- | ------------------------------------------------ |
| **Read File**             | `json.load(f)`               | `pd.read_excel("file.xlsx")`                     |
| **Write File**            | `json.dump(data, f)`         | `df.to_excel("file.xlsx")`                       |
| **Append Data**           | Modify dictionary & re-write | Use `ExcelWriter` (`mode="a"`)                   |
| **Read Specific Columns** | `data["key"]`                | `pd.read_excel("file.xlsx", usecols=["A", "B"])` |
| **Modify Data**           | `data["key"] = "value"`      | `df.loc[row, "column"] = value`                  |
| **Convert to Dictionary** | `json.loads(json_string)`    | `df.to_dict()`                                   |

---

This **concise cheatsheet** covers the **most-used JSON & Excel file operations** in Python! 🚀
