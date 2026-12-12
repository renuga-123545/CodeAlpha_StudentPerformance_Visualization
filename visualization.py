import pandas as pd
import matplotlib.pyplot as plt

# Read student data
data = pd.read_csv("students.csv")

# Calculate average marks
data["Average"] = data[["Maths", "Science", "English"]].mean(axis=1)

# Graph 1: Student Marks
plt.figure(figsize=(8, 5))
plt.bar(data["Name"], data["Average"])
plt.title("Student Average Marks")
plt.xlabel("Student Name")
plt.ylabel("Average Marks")
plt.savefig("student_marks.png")
plt.show()
plt.close()

# Graph 2: Subject Performance
subject_average = data[["Maths", "Science", "English"]].mean()

plt.figure(figsize=(8, 5))
plt.bar(subject_average.index, subject_average.values)
plt.title("Subject Performance")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.savefig("subject_performance.png")
plt.show()
plt.close()

# Graph 3: Gender Distribution
gender_count = data["Gender"].value_counts()

plt.figure(figsize=(6, 6))
plt.pie(gender_count.values, labels=gender_count.index,
        autopct="%1.1f%%")
plt.title("Gender Distribution")
plt.savefig("gender_distribution.png")
plt.show()
plt.close()

# Graph 4: Attendance
plt.figure(figsize=(8, 5))
plt.bar(data["Name"], data["Attendance"])
plt.title("Student Attendance")
plt.xlabel("Student Name")
plt.ylabel("Attendance Percentage")
plt.savefig("attendance.png")
plt.show()
plt.close()

print("All graphs created successfully!")