'''
Assignment Number (19th Feb 2026)
Assignment Name : Student Data Manager
Description : Store student data and calculate results.
'''

students = {
    "Arjun": 86,
    "Sanya": 95,
    "Rohan": 78,
    "Ishaan": 88,
    "Ananya": 94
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