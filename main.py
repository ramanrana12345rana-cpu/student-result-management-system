
print("===== STUDENT RESULT MANAGEMENT SYSTEM =====")

name = input("Enter student name: ")

marks = []

for i in range(1, 6):
    score = int(input(f"Enter marks for subject {i}: "))

    if score < 0 or score > 100:
        print("Invalid marks! Enter marks between 0 and 100.")
        break

    marks.append(score)

if len(marks) == 5:
    total = sum(marks)
    average = total / 5

    print("\nStudent Name:", name)
    print("Total Marks:", total)
    print("Average:", average)

    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 40:
        grade = "D"
    else:
        grade = "Fail"

    print("Grade:", grade)
    
else:
    print("Invalid marks! Result cannot be calculated.")
