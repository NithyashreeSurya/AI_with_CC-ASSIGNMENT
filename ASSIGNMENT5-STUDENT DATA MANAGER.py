students = {
    "Ashith": 86,
    "Rahul": 95,
    "Meena": 78,
    "Abhi": 88,
    "Kira": 94
}
topper = max(students, key=students.get)
average = sum(students.values()) / len(students)
print("Topper:", topper, students[topper])
print("Class Average:", average)
for name, marks in students.items():
    if marks >= 90:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    else:
        grade = "C"
    print(name, "Marks:", marks, "Grade:", grade)