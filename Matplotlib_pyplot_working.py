
"""
# learing to convert the data into visulization chart graph manula

import matplotlib.pyplot as plt 
# a simple matplotilb 
names = ["Amit", "Priya", "Rahul", "Sneha"]
marks = [85, 92, 45, 88]
age = [25, 15, 45, 65]
plt.bar(names, marks)

plt.title("Student Marks")
plt.xlabel("Student Names")
plt.ylabel("Marks")
plt.show()
"""

# importing from the data csv file  pandas and matplotlib
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("DataStudent .csv")
print(df.head())
print(df.columns)
plt.bar(df["Name"] , df["Marks"])
plt.title("Student Performance Analysis")
plt.xlabel("Student Names")
plt.ylabel("Marks")
plt.savefig("student_marks_chart.png")
plt.show()