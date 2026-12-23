
import pandas as pd

# Load dataset
data = pd.read_csv("dataset/StudentPerformanceFactors.csv")

# Display dataset information
print("Dataset Shape:")
print(data.shape)

print("\nFirst 5 Records:")
print(data.head())

print("\nDataset Information:")
data.info()

print("\nStatistical Summary:")
print(data.describe())

print("\nMissing Values:")
print(data.isnull().sum())


import matplotlib.pyplot as plt

# Study hours vs Exam score
plt.figure(figsize=(8, 5))

plt.scatter(
    data["Hours_Studied"],
    data["Exam_Score"]
)

plt.xlabel("Hours Studied")
plt.ylabel("Exam Score")
plt.title("Study Hours vs Exam Performance")

plt.show()


# Attendance vs Exam score
plt.figure(figsize=(8, 5))

plt.scatter(
    data["Attendance"],
    data["Exam_Score"]
)

plt.xlabel("Attendance")
plt.ylabel("Exam Score")
plt.title("Attendance vs Exam Performance")

plt.show()
