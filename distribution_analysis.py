import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import numpy as np

salary = [
    25000, 28000, 30000, 32000,
    35000, 36000, 38000, 40000,
    42000, 45000, 48000, 50000,
    150000
]

sns.boxplot(y=salary)

plt.title("Salary Distribution")
plt.ylabel("Salary")

print("frequency: ",Counter(salary))
plt.ylabel("Salary")

sns.boxplot(salary)
plt.show()

print("Minimum:", np.min(salary))
# print("Q1:", np.percentile(salary, 25))
print("Median:", np.median(salary))
# print("Q3:", np.percentile(salary, 75))
print("Maximum:", np.max(salary))