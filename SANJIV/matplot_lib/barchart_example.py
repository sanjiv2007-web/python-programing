import matplotlib.pyplot as plt

categories = ["maths","computer science","english","tamil","chemistry"]
scores = [79,82,76,56,72]

plt.bar(categories,scores,color="yellow")
plt.xlabel("subjects")
plt.ylabel("scores")
plt.title("exams scores by subjects")

plt.grid()
plt.show()