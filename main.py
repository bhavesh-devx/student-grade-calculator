
print("================================")
print("     STUDENT GRADE CALCULATOR")
print("================================")

name = input("Enter student name: ")

subjects = ["English", "Mathematics", "Science", "Computer", "Physics"]

total = 0
passed = True

for subject in subjects:
    marks = float(input("Enter marks for " + subject + ": "))

    total = total + marks

    if marks < 35:
        passed = False

percentage = total / len(subjects)

print("\n========== RESULT ==========")
print("Student Name:", name)
print("Total Marks:", total)
print("Percentage:", percentage, "%")

if passed:
    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 35:
        grade = "D"
    else:
        grade = "F"

    result = "PASS"
else:
    grade = "F"
    result = "FAIL"

print("Grade:", grade)
print("Result:", result)
print("============================")
