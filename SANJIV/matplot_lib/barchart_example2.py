import matplotlib.pyplot as plt

departments = ["it","finance","hr"]
salaries = [5000,6000,7000]

plt.bar(departments,salaries,color = ["blue","red","grey"],width=0.5)
plt.title("average salaries by department")
plt.xlabel("department")
plt.ylabel("average salary")

plt.barh(departments,salaries,color ="blue")
plt.title("average salaries by department")
plt.xlabel("department")
plt.ylabel("average salary")

plt.show()