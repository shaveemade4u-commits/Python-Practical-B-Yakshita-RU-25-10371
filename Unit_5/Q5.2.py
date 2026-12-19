# Name: B Yakshita
# ERP Number: RU-25-10371
# Unit: 5
# Question: 5.2 - Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt

# Data of 20 students in 5 subjects.
data = {
    "Name": ["Aarav", "Diya", "Rohan", "Meera", "Kabir", "Anaya", "Ishaan", "Sara", "Vihaan", "Tara", "Arjun", "Ira", "Dev", "Maya", "Reyansh", "Kiara", "Aditya", "Nisha", "Manav", "Aanya"],
    "Python": [85, 92, 76, 68, 55, 88, 72, 95, 43, 81, 90, 64, 78, 86, 59, 93, 70, 82, 48, 89],
    "Maths": [80, 95, 70, 72, 60, 91, 75, 89, 50, 84, 94, 67, 73, 88, 62, 96, 71, 79, 53, 90],
    "English": [78, 90, 82, 75, 58, 85, 69, 92, 45, 80, 88, 70, 77, 84, 61, 91, 74, 83, 52, 87],
    "DBMS": [88, 94, 74, 70, 62, 90, 77, 96, 48, 83, 92, 66, 79, 89, 60, 95, 72, 81, 55, 91],
    "Statistics": [82, 91, 78, 69, 57, 87, 73, 94, 46, 85, 89, 65, 76, 86, 58, 92, 68, 80, 51, 88]
}

df = pd.DataFrame(data)
subjects = ["Python", "Maths", "English", "DBMS", "Statistics"]

# Calculate subject averages, totals, percentages and letter grades.
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def find_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(find_grade)
subject_averages = df[subjects].mean()
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)

print("--- STUDENT PERFORMANCE REPORT ---")
print(df[["Name", "Total", "Percentage", "Grade"]].to_string(index=False))
print("\nSubject averages:\n", subject_averages.round(2))
print("\nGrade distribution (%):\n", (grade_counts / len(df) * 100).round(2))

# (a) Colored bar chart comparing average marks in each subject.
plt.figure(figsize=(9, 5))
colors = ["steelblue", "orange", "seagreen", "mediumpurple", "indianred"]
bars = plt.bar(subjects, subject_averages.values, color=colors, edgecolor="black", label="Average marks")
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 110)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, height + 1, f"{height:.1f}", ha="center", va="bottom")
plt.tight_layout()
plt.savefig("subject_average.png", dpi=300)
plt.close()

# (b) Pie chart showing grade percentages, with the largest slice exploded.
plt.figure(figsize=(7, 6))
explode = [0.12 if count == grade_counts.max() and count > 0 else 0 for count in grade_counts]
plt.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%", explode=explode, startangle=90)
plt.title("Grade Distribution")
plt.legend(grade_counts.index, title="Grades", loc="best")
plt.tight_layout()
plt.savefig("grade_distribution.png", dpi=300)
plt.close()

# (c) Histogram showing the distribution of overall percentages.
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=6, edgecolor="black", label="Students")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Overall Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.close()

df.to_csv("student_performance.csv", index=False)
print("\nSaved all three high-resolution charts and student_performance.csv.")
