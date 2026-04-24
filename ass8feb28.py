import pandas as pd
import matplotlib.pyplot as plt

# load dataset
df = pd.read_csv("student.csv.txt")

# 🔹 1. Bar Chart (Marks of each student)
plt.figure()
plt.bar(df["Name"], df["Marks"])
plt.title("Marks of Students")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# 🔹 2. Pie Chart (Subject distribution)
plt.figure()
df["Subject"].value_counts().plot.pie(autopct='%1.1f%%')
plt.title("Subject Distribution")
plt.ylabel("")
plt.show()

# 🔹 3. Histogram (Marks distribution)
plt.figure()
plt.hist(df["Marks"])
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()