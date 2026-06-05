# **📌 Matplotlib Cheatsheet (Quick Reference Guide) 🎨**

Matplotlib is a powerful Python library for **data visualization**. Below is a **concise cheatsheet** covering the most commonly used functions and techniques.

---

## **1️⃣ Basic Plotting**

### **📍 Import & Setup**

```python
import matplotlib.pyplot as plt  # Import Matplotlib
import numpy as np

# Sample data
x = np.linspace(0, 10, 100)  # 100 points from 0 to 10
y = np.sin(x)
```

### **📍 Basic Line Plot**

```python
plt.plot(x, y, label="Sine Wave")  # Line plot
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Basic Line Plot")
plt.legend()  # Show legend
plt.show()
```

---

## **2️⃣ Customizing Plots**

### **📍 Line Styles, Colors & Markers**

```python
plt.plot(x, y, linestyle="--", color="r", marker="o", linewidth=2, markersize=5)
plt.show()
```

- **Linestyles:** `"-"`, `"--"`, `"-."`, `":"`
- **Markers:** `"o"`, `"s"`, `"D"`, `"x"`, `"*"`, `"+"`
- **Colors:** `"r"` (red), `"g"` (green), `"b"` (blue), `"k"` (black), `"c"` (cyan), `"#FF5733"` (hex)

---

## **3️⃣ Scatter Plot**

```python
plt.scatter(x, y, color="b", marker="x", s=50, alpha=0.7)  # s = size, alpha = transparency
plt.title("Scatter Plot Example")
plt.show()
```

---

## **4️⃣ Bar Chart**

```python
categories = ["A", "B", "C", "D"]
values = [10, 20, 15, 25]

plt.bar(categories, values, color=["blue", "orange", "green", "red"])
plt.xlabel("Categories")
plt.ylabel("Values")
plt.title("Bar Chart Example")
plt.show()
```

#### **📍 Horizontal Bar Chart**

```python
plt.barh(categories, values, color="purple")
plt.title("Horizontal Bar Chart")
plt.show()
```

---

## **5️⃣ Histogram (Distribution)**

```python
data = np.random.randn(1000)  # Generate 1000 random points

plt.hist(data, bins=30, color="green", edgecolor="black", alpha=0.7)
plt.xlabel("Values")
plt.ylabel("Frequency")
plt.title("Histogram Example")
plt.show()
```

---

## **6️⃣ Pie Chart**

```python
sizes = [30, 20, 45, 5]
labels = ["A", "B", "C", "D"]

plt.pie(sizes, labels=labels, autopct="%1.1f%%", colors=["red", "blue", "green", "purple"], startangle=140)
plt.title("Pie Chart Example")
plt.show()
```

---

## **7️⃣ Subplots (Multiple Plots)**

```python
fig, ax = plt.subplots(2, 2, figsize=(8, 6))  # 2x2 grid

ax[0, 0].plot(x, y, color="red")  # Top-left
ax[0, 1].scatter(x, y, color="blue")  # Top-right
ax[1, 0].bar(categories, values, color="green")  # Bottom-left
ax[1, 1].hist(data, bins=20, color="orange")  # Bottom-right

plt.tight_layout()  # Adjust spacing
plt.show()
```

---

## **8️⃣ Adding Grid, Legends & Text**

```python
plt.plot(x, y, label="Sine Wave", color="purple")

plt.grid(True, linestyle="--", linewidth=0.5)  # Add grid
plt.legend(loc="upper right")  # Add legend
plt.text(5, 0, "Midpoint", fontsize=12, color="red")  # Add annotation
plt.show()
```

---

## **9️⃣ Logarithmic & Twin Axes**

```python
plt.semilogy(x, np.exp(x))  # Logarithmic Y scale
plt.show()
```

```python
fig, ax1 = plt.subplots()
ax2 = ax1.twinx()  # Create a second Y-axis

ax1.plot(x, y, "g-")  # Green solid line
ax2.plot(x, np.cos(x), "b--")  # Blue dashed line

ax1.set_ylabel("Sine", color="g")
ax2.set_ylabel("Cosine", color="b")

plt.show()
```

---

## **🔟 Save Plot to File**

```python
plt.savefig("plot.png", dpi=300, bbox_inches="tight")  # Save with high resolution
```

---

## **📌 Summary Table of Common Methods**

| Task             | Command                              |
| ---------------- | ------------------------------------ |
| **Basic Plot**   | `plt.plot(x, y)`                     |
| **Scatter Plot** | `plt.scatter(x, y, marker='o')`      |
| **Bar Chart**    | `plt.bar(x, y)`                      |
| **Histogram**    | `plt.hist(data, bins=20)`            |
| **Pie Chart**    | `plt.pie(sizes, labels=labels)`      |
| **Subplots**     | `fig, ax = plt.subplots(2,2)`        |
| **Grid**         | `plt.grid(True)`                     |
| **Legend**       | `plt.legend(loc="upper right")`      |
| **X/Y Labels**   | `plt.xlabel("X")`, `plt.ylabel("Y")` |
| **Title**        | `plt.title("My Plot")`               |
| **Save Figure**  | `plt.savefig("plot.png")`            |

---

## **🚀 Final Tips**

1. **Always use `plt.show()`** to display your plot.
2. **Use `figsize=(width, height)`** to adjust figure size.
3. **Use `tight_layout()`** for better subplot spacing.
4. **Set `alpha=0.5`** for transparency in overlapping plots.
5. **Use `np.linspace()`** for smooth curves in line plots.

---

This **Matplotlib Cheatsheet** provides a quick reference for common visualization tasks. 🎨🔥 Would you like a **Seaborn** cheatsheet next? 🚀
