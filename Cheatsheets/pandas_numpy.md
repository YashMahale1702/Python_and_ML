### **NumPy & Pandas – Summary with Most Used Methods**

**NumPy** (Numerical Python) and **Pandas** (Python Data Analysis Library) are essential libraries for data science and machine learning. Below is a quick summary of both, along with their most commonly used methods.

---

## **NumPy Overview**

**NumPy** provides support for large, multi-dimensional arrays and matrices, along with mathematical functions to operate on them.

### **Most Used NumPy Functions**

#### **1. Creating Arrays**

```python
import numpy as np

arr = np.array([1, 2, 3, 4])   # 1D array
matrix = np.array([[1, 2], [3, 4]])  # 2D array
zeros = np.zeros((3, 3))  # 3x3 array of zeros
ones = np.ones((2, 2))  # 2x2 array of ones
identity = np.eye(3)  # 3x3 identity matrix
rand = np.random.rand(2, 3)  # Random 2x3 array
```

#### **2. Array Operations**

```python
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

sum_arr = arr1 + arr2  # Element-wise addition
diff_arr = arr1 - arr2  # Element-wise subtraction
prod_arr = arr1 * arr2  # Element-wise multiplication
div_arr = arr1 / arr2  # Element-wise division
dot_product = np.dot(arr1, arr2)  # Dot product
```

#### **3. Indexing & Slicing**

```python
arr = np.array([10, 20, 30, 40, 50])
print(arr[0])     # First element (10)
print(arr[1:4])   # Slice [20, 30, 40]
arr[2] = 100      # Modify element
```

#### **4. Statistical & Mathematical Functions**

```python
arr = np.array([1, 2, 3, 4, 5])

print(np.mean(arr))   # Mean
print(np.median(arr)) # Median
print(np.std(arr))    # Standard Deviation
print(np.min(arr))    # Minimum value
print(np.max(arr))    # Maximum value
print(np.sum(arr))    # Sum of elements
print(np.cumsum(arr)) # Cumulative sum
```

#### **5. Reshaping & Transposing**

```python
arr = np.arange(1, 7).reshape(2, 3)  # Reshape 1D to 2D
print(arr.T)  # Transpose
```

---

## **Pandas Overview**

**Pandas** is used for data manipulation and analysis, built on top of NumPy.

### **Most Used Pandas Functions**

#### **1. Creating DataFrames & Series**

```python
import pandas as pd

# Creating Series
s = pd.Series([10, 20, 30, 40])

# Creating DataFrame
data = {'Name': ['Alice', 'Bob', 'Charlie'],
        'Age': [25, 30, 35],
        'Salary': [50000, 60000, 70000]}

df = pd.DataFrame(data)
print(df)
```

#### **2. Reading & Writing Data**

```python
df = pd.read_csv('data.csv')   # Read CSV
df.to_csv('output.csv', index=False)  # Write CSV
df = pd.read_excel('data.xlsx')  # Read Excel
df.to_excel('output.xlsx', index=False)  # Write Excel
```

#### **3. Data Inspection**

```python
print(df.head(5))  # First 5 rows
print(df.tail(5))  # Last 5 rows
print(df.info())   # Data summary
print(df.describe())  # Statistical summary
```

#### **4. Selecting Data**

```python
print(df['Age'])      # Select single column
print(df[['Name', 'Salary']])  # Select multiple columns
print(df.iloc[1])     # Select row by index
print(df.loc[1, 'Name'])  # Select specific value
```

#### **5. Filtering & Conditional Selection**

```python
filtered_df = df[df['Age'] > 30]  # Rows where Age > 30
```

#### **6. Sorting & Grouping**

```python
df_sorted = df.sort_values('Age', ascending=False)  # Sort by Age
df_grouped = df.groupby('Age').mean()  # Group by Age and take mean
```

#### **7. Handling Missing Data**

```python
df.fillna(0)  # Replace NaN with 0
df.dropna()  # Drop rows with NaN
df.isnull().sum()  # Count missing values
```

#### **8. Adding & Modifying Columns**

```python
df['New_Column'] = df['Salary'] * 1.1  # Add new column
df.rename(columns={'Age': 'Years'}, inplace=True)  # Rename column
```

#### **9. Merging & Joining DataFrames**

```python
df1 = pd.DataFrame({'ID': [1, 2, 3], 'Name': ['A', 'B', 'C']})
df2 = pd.DataFrame({'ID': [1, 2, 3], 'Salary': [50000, 60000, 70000]})

merged_df = pd.merge(df1, df2, on='ID')  # Merge on ID column
```

---

## **Summary Table of Common Methods**

| Task                    | NumPy                        | Pandas                         |
| ----------------------- | ---------------------------- | ------------------------------ |
| Create Array/DataFrame  | `np.array()`                 | `pd.DataFrame()`               |
| Generate Zeros/Ones     | `np.zeros()` / `np.ones()`   | N/A                            |
| Generate Random Numbers | `np.random.rand()`           | `df.sample()`                  |
| Reshape Data            | `arr.reshape()`              | `df.pivot_table()`             |
| Transpose               | `arr.T`                      | `df.T`                         |
| Mean                    | `np.mean(arr)`               | `df.mean()`                    |
| Standard Deviation      | `np.std(arr)`                | `df.std()`                     |
| Min/Max                 | `np.min(arr)`, `np.max(arr)` | `df.min()`, `df.max()`         |
| Summation               | `np.sum(arr)`                | `df.sum()`                     |
| Sorting                 | `np.sort(arr)`               | `df.sort_values()`             |
| Filtering               | `arr[arr > 5]`               | `df[df['col'] > 5]`            |
| Handling Missing Data   | N/A                          | `df.fillna()`, `df.dropna()`   |
| Read CSV                | N/A                          | `pd.read_csv('file.csv')`      |
| Merge Data              | N/A                          | `pd.merge(df1, df2, on='key')` |

---

## **Final Thoughts**

- **NumPy** is mainly for numerical computations and array operations.
- **Pandas** is built on NumPy and provides high-level data manipulation tools.
- Both are **essential** for data science and machine learning.

Would you like deeper insights or hands-on exercises? 🚀
