import matplotlib.pyplot as plt
months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [100, 150, 120, 180, 200]
plt.bar(months, sales, color="skyblue")
plt.title("Montly Sales Chart")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.savefig("sales_chart.png")
plt.show()