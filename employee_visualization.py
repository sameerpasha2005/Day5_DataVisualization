import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = {
    "Employee_ID": [
        101, 102, 103, 104, 105,
        106, 107, 108, 109, 110,
        111, 112, 113, 114, 115,
        116, 117, 118, 119, 120
    ],

    "Employee_Name": [
        "Arun", "Priya", "Rahul", "Sneha", "Kiran",
        "Anjali", "Vijay", "Divya", "Rohit", "Pooja",
        "Suresh", "Neha", "Ajay", "Meena", "Ramesh",
        "Kavya", "Sanjay", "Lakshmi", "Naveen", "Swathi"
    ],

    "Department": [
        "IT", "HR", "Finance", "Marketing", "IT",
        "HR", "Finance", "Marketing", "IT", "HR",
        "Finance", "Marketing", "IT", "HR", "Finance",
        "Marketing", "IT", "HR", "Finance", "Marketing"
    ],

    "Age": [
        24, 26, 28, 30, 32,
        35, 29, 27, 38, 31,
        40, 33, 25, 29, 34,
        36, 41, 38, 27, 31
    ],

    "Experience": [
        1, 2, 3, 5, 7,
        10, 4, 3, 12, 6,
        15, 8, 2, 4, 9,
        11, 16, 13, 3, 6
    ],

    "Salary": [
        30000, 35000, 40000, 48000, 55000,
        62000, 45000, 42000, 75000, 52000,
        85000, 58000, 36000, 44000, 65000,
        70000, 90000, 78000, 39000, 51000
    ],

    "Working_Hours": [
        40, 42, 43, 45, 46,
        44, 42, 41, 48, 43,
        47, 44, 41, 42, 45,
        46, 49, 45, 41, 43
    ],

    "Performance_Score": [
        72, 78, 81, 85, 88,
        91, 83, 80, 94, 87,
        95, 89, 76, 82, 90,
        92, 96, 93, 79, 86
    ]
}

df = pd.DataFrame(data)

print(df)

corr = df.corr(numeric_only=True)

sns.heatmap(
    corr,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Employee Data Correlation Heatmap")
# Calculate correlation
corr = df.corr(numeric_only=True)

# Get correlation with Salary
salary_corr = corr["Salary"].drop("Salary")

# Create bar chart
plt.figure(figsize=(10, 5))

sns.barplot(
    x=salary_corr.index,
    y=salary_corr.values
)

plt.title("Correlation with Salary")
plt.xlabel("Variables")
plt.ylabel("Correlation")
plt.xticks(rotation=45)

plt.axhline(0, color="black", linewidth=1)

plt.show()