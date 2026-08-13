import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


data = {
    "Experience": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Age": [22, 24, 26, 28, 30, 32, 34, 36, 38, 40],
    "Salary": [25000, 28000, 32000, 36000, 40000, 45000, 50000, 55000, 60000, 65000],
    "Working Hours": [40, 42, 45, 44, 46, 48, 47, 50, 49, 52],
    "Performance Score": [60, 65, 68, 72, 75, 80, 82, 85, 88, 92]
}

df = pd.DataFrame(data)

print(df)
corr = df.corr()

# Create heatmap
sns.heatmap(corr, annot=True)

plt.title("Correlation Heatmap")
plt.show()