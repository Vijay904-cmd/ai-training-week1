import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("employees.csv")

#chart
avg_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(8, 5))
bars = plt.bar(avg_salary.index, avg_salary.values)

plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

plt.bar_label(bars, fmt="%.2f")

plt.savefig("bar_chart.png")
plt.show()


plt.figure(figsize=(8, 5))

plt.hist(df["salary"], bins=5, edgecolor="black")

plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")

plt.savefig("histogram.png")
plt.show()




plt.figure(figsize=(8, 5))

for dept in df["department"].unique():
    data = df[df["department"] == dept]

    plt.scatter(data["id"], data["salary"], label=dept)

plt.title("ID vs Salary by Department")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()

plt.savefig("scatter_plot.png")
plt.show()




months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

plt.figure(figsize=(8, 5))

plt.plot(months, sales, marker="o")

plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Sales")

plt.savefig("line_chart.png")
plt.show()