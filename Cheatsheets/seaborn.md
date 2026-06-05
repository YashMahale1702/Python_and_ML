# **📌 Seaborn Cheatsheet (Quick Reference Guide) 🎨**

**Seaborn** is a Python data visualization library built on Matplotlib. It provides a **high-level API for statistical graphics**.

---

## **🔹 1. Importing Seaborn & Setup**

```python
import seaborn as sns
import matplotlib.pyplot as plt

# Load sample dataset
tips = sns.load_dataset("tips")

# Set Seaborn style
sns.set_style("darkgrid")  # Options: "whitegrid", "dark", "white", "ticks"
```

---

## **🔹 2. Basic Plots**

### **📍 Scatter Plot**

```python
sns.scatterplot(data=tips, x="total_bill", y="tip", hue="sex", style="smoker", size="size")
plt.show()
```

✅ **Features:**

- `hue="sex"` → Different colors for Male & Female
- `style="smoker"` → Different markers for smokers
- `size="size"` → Adjust point size based on size

---

### **📍 Line Plot**

```python
sns.lineplot(data=tips, x="total_bill", y="tip", hue="sex")
plt.show()
```

✅ **Useful for trends over time!**

---

## **🔹 3. Categorical Plots**

### **📍 Bar Plot (Categorical Data)**

```python
sns.barplot(data=tips, x="day", y="total_bill", hue="sex")
plt.show()
```

✅ **Compares mean total_bill across days, grouped by gender.**

---

### **📍 Count Plot (Frequency of Categories)**

```python
sns.countplot(data=tips, x="day", hue="sex")
plt.show()
```

✅ **Similar to a bar plot, but counts occurrences instead.**

---

### **📍 Box Plot (Distribution & Outliers)**

```python
sns.boxplot(data=tips, x="day", y="total_bill", hue="sex")
plt.show()
```

✅ **Shows median, quartiles, and outliers.**

---

### **📍 Violin Plot (Combination of KDE & Boxplot)**

```python
sns.violinplot(data=tips, x="day", y="total_bill", hue="sex", split=True)
plt.show()
```

✅ **Displays KDE and box plot in one.**

---

## **🔹 4. Distribution Plots**

### **📍 Histogram + KDE**

```python
sns.histplot(tips["total_bill"], bins=30, kde=True)
plt.show()
```

✅ **Histogram with KDE overlay.**

---

### **📍 KDE Plot (Smooth Distribution)**

```python
sns.kdeplot(data=tips, x="total_bill", hue="sex", fill=True)
plt.show()
```

✅ **Shows smooth probability density.**

---

## **🔹 5. Correlation & Matrix Plots**

### **📍 Heatmap (Correlation Matrix)**

```python
corr = tips.corr()
sns.heatmap(corr, annot=True, cmap="coolwarm", linewidths=0.5)
plt.show()
```

✅ **Displays correlation between numeric variables.**

---

### **📍 Pairplot (Scatter Matrix)**

```python
sns.pairplot(tips, hue="sex")
plt.show()
```

✅ **Plots scatter plots between all numeric variables.**

---

## **🔹 6. Customizing Seaborn Plots**

### **📍 Change Style & Context**

```python
sns.set_style("whitegrid")  # Background styles: "white", "dark", "ticks"
sns.set_context("talk")  # Context: "paper", "notebook", "talk", "poster"
```

### **📍 Customize Colors**

```python
sns.set_palette("pastel")  # Other options: "deep", "muted", "bright", "dark"
```

### **📍 Add Titles & Labels**

```python
sns.boxplot(data=tips, x="day", y="total_bill")
plt.title("Boxplot of Total Bill by Day")
plt.xlabel("Day of the Week")
plt.ylabel("Total Bill ($)")
plt.show()
```

---

## **🔹 7. Saving a Seaborn Plot**

```python
sns.histplot(tips["total_bill"], bins=20, kde=True)
plt.savefig("histogram.png", dpi=300, bbox_inches="tight")
```

✅ **Saves the plot as a high-resolution PNG file.**

---

## **📌 Summary Table of Seaborn Functions**

| Plot Type        | Function            |
| ---------------- | ------------------- |
| **Scatter Plot** | `sns.scatterplot()` |
| **Line Plot**    | `sns.lineplot()`    |
| **Bar Plot**     | `sns.barplot()`     |
| **Count Plot**   | `sns.countplot()`   |
| **Box Plot**     | `sns.boxplot()`     |
| **Violin Plot**  | `sns.violinplot()`  |
| **Histogram**    | `sns.histplot()`    |
| **KDE Plot**     | `sns.kdeplot()`     |
| **Pair Plot**    | `sns.pairplot()`    |
| **Heatmap**      | `sns.heatmap()`     |

---

## **🚀 Final Tips**

- **Use `hue=`** to color by categories.
- **Set styles with `sns.set_style()`** for a polished look.
- **Use `pairplot()`** for quick data exploration.
- **Always add `plt.show()`** to display the plot.

---

This **Seaborn Cheatsheet** will help you quickly visualize your data! 🎨🔥 Want a **hands-on practice project** next? 🚀
