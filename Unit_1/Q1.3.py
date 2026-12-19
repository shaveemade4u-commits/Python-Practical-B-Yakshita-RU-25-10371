# Name: B Yakshita
# ERP Number: RU-25-10371
# Unit: 1
# Question: 1.3 - Immutable Student Gradebook Analytics

students = []
n = int(input("Enter number of students: "))

for i in range(n):
    print("\nStudent", i + 1)
    roll_no = input("Enter ERP Number: ")
    name = input("Enter name: ")
    marks = []
    for j in range(4):
        mark = float(input("Enter marks in subject " + str(j + 1) + " (out of 100): "))
        marks.append(mark)
    student = (roll_no, name, tuple(marks))
    students.append(student)

# Store all records as a tuple of tuples.
students = tuple(students)

results = []
subject_totals = [0, 0, 0, 0]
pass_all = 0

for roll_no, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    if all(mark >= 40 for mark in marks):
        pass_all += 1

    for j in range(4):
        subject_totals[j] += marks[j]
    results.append((name, total, percentage, grade))

print("\n--- STUDENT GRADEBOOK ---")
for roll_no, name, marks in students:
    for result in results:
        if result[0] == name:
            print("Roll:", roll_no, "| Name:", name, "| Marks:", marks,
                  "| Total:", result[1], "| Percentage:", round(result[2], 2),
                  "| Grade:", result[3])
            break

if results:
    topper = max(results, key=lambda item: item[2])
    lowest = min(results, key=lambda item: item[2])
    print("\nClass topper:", topper[0], "-", round(topper[2], 2), "%")
    print("Lowest scorer:", lowest[0], "-", round(lowest[2], 2), "%")
    print("Subject-wise averages:", [round(total / n, 2) for total in subject_totals])
    print("Students passing all subjects:", pass_all)
    ranked_names = tuple(item[0] for item in sorted(results, key=lambda item: item[2], reverse=True))
    print("Ranked tuple of names:", ranked_names)
else:
    print("No student records were entered.")
