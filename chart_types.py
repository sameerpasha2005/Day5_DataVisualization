import matplotlib.pyplot as plt

months=["jan","feb","mar","apr","may"]
sales=[120,150,180,160,200]

plt.plot(months,sales, marker="o")

plt.title("monthly sales")
plt.xlabel("month")
plt.ylabel("sales")
plt.grid()

plt.show()

plt.bar(months,sales)
plt.show()

plt.scatter(months,sales)
plt.show()

plt.pie(sales, labels=months)
plt.show()