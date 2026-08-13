import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = {
    "months" : ["Jan", "Feb", "Mar", "Apr", "May"],
    "sales" : [12000, 15000, 18000, 14000, 22000] 
}

df = pd.DataFrame(data)

sns.lineplot(data=df, x="months", y="sales", label="o")
plt.title("months sales")
plt.show()

sns.barplot(data=df, x="months", y="sales",label="o")
plt.title("months sales")
plt.show()

sns.scatterplot(data=df, x="months", y="sales" , label="o")
plt.title("months sales")
plt.show()

sns.histplot(data=df, x="months", y="sales", label="o")
plt.title("months sales")
plt.show()

sns.boxplot(data=df, x="months", y="sales", label="o")
plt.title("months sales")
plt.show()

sns.countplot(data=df, x="months", y="sales", label="o")
plt.title("months sales")
plt.show()