
students = []

def add_student():
    name = input("\nEnter student name: ")
    marks = []

    subjects = ["Maths", "Python", "Java", "DBMS", "English"]

    for subject in subjects:
        mark = float(input(f"Enter {subject} marks: "))

        if mark < 0 or mark > 100:
            print("Enter marks between 0 and 100.")
            return

        marks.append(mark)

    total = sum(marks)
    percentage = total / len(marks)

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

    status = "Pass" if all(m >= 35 for m in marks) else "Fail"

    students.append({
        "name": name,
        "marks": marks,
        "total": total,
        "percentage": percentage,
        "grade": grade,
        "status": status
    })

    print("Student added successfully!")


def display_students():
    if not students:
        print("No student records found.")
        return

    print("\n===== STUDENT RESULTS =====")

    for s in students:
        print("\nName:", s["name"])
        print("Marks:", s["marks"])
        print("Total:", s["total"], "/ 500")
        print("Percentage:", round(s["percentage"], 2), "%")
        print("Grade:", s["grade"])
        print("Result:", s["status"])


def find_topper():
    if not students:
        print("No student records found.")
        return

    topper = max(students, key=lambda x: x["percentage"])

    print("\nClass Topper:", topper["name"])
    print("Percentage:", topper["percentage"], "%")


while True:
    print("\n===== STUDENT PERFORMANCE ANALYZER =====")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Find Class Topper")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        find_topper()
    elif choice == "4":
        print("Thank you!")
        break
    else:
        print("Invalid choice! Try again.")
