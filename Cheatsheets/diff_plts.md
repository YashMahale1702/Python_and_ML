### **🔹 Difference in Calling Plot Methods (`plt` vs. `sns`)**

| **Plot Type**    | **Matplotlib (`plt`)**                | **Seaborn (`sns`)**                                |
| ---------------- | ------------------------------------- | -------------------------------------------------- |
| **Line Plot**    | `plt.plot(x, y)`                      | `sns.lineplot(x=x, y=y, data=df)`                  |
| **Scatter Plot** | `plt.scatter(x, y)`                   | `sns.scatterplot(x=x, y=y, data=df)`               |
| **Bar Chart**    | `plt.bar(x, y)`                       | `sns.barplot(x=x, y=y, data=df)`                   |
| **Histogram**    | `plt.hist(x, bins=10)`                | `sns.histplot(x=x, bins=10, kde=True)`             |
| **Box Plot**     | `plt.boxplot(data)`                   | `sns.boxplot(x=x, y=y, data=df)`                   |
| **Violin Plot**  | ❌ (Not available)                    | `sns.violinplot(x=x, y=y, data=df)`                |
| **Heatmap**      | `plt.imshow(matrix, cmap='coolwarm')` | `sns.heatmap(matrix, annot=True, cmap='coolwarm')` |
| **Pie Chart**    | `plt.pie(sizes, labels=labels)`       | ❌ (Not available in Seaborn)                      |
| **KDE Plot**     | ❌ (Not available)                    | `sns.kdeplot(x=x, fill=True)`                      |
| **Pair Plot**    | ❌ (Not available)                    | `sns.pairplot(df, hue="category")`                 |

✅ **Matplotlib (`plt`)** uses **basic functions** (`plot()`, `scatter()`, `hist()`).  
✅ **Seaborn (`sns`)** provides **enhanced functions** that work **directly with DataFrames** (`x=`, `y=`, `data=`).
