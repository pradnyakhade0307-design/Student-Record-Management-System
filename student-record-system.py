# Student Record Management System with Average Marks

students = []

# Add Student
def add_student():
    student = {
        "Name": input("Enter Name: "),
        "Age": input("Enter Age: "),
        "Subject": input("Enter Subject: "),
        "Marks": float(input("Enter Marks: "))
    }

    students.append(student)
    print("Student added successfully!\n")


# View Students
def view_students():
    if not students:
        print("No student records found!\n")
        return

    print("\n===== Student Records =====")

    for i, student in enumerate(students, start=1):
        print(f"\nStudent {i}")

        for key, value in student.items():
            print(f"{key}: {value}")


# Search Student
def search_student():
    name = input("Enter student name to search: ")

    for student in students:
        if student["Name"].lower() == name.lower():

            print("\nStudent Found:")

            for key, value in student.items():
                print(f"{key}: {value}")

            return

    print("Student not found!\n")


# Update Student
def update_student():
    name = input("Enter student name to update: ")

    for student in students:

        if student["Name"].lower() == name.lower():

            student["Age"] = input("Enter New Age: ")
            student["Subject"] = input("Enter New Subject: ")
            student["Marks"] = float(input("Enter New Marks: "))

            print("Student updated successfully!\n")
            return

    print("Student not found!\n")


# Delete Student
def delete_student():
    name = input("Enter student name to delete: ")

    for student in students:

        if student["Name"].lower() == name.lower():
            students.remove(student)

            print("Student deleted successfully!\n")
            return

    print("Student not found!\n")


# Calculate Average Marks
def average_marks():

    if not students:
        print("No student records available!\n")
        return

    total = 0

    for student in students:
        total += student["Marks"]

    avg = total / len(students)

    print(f"\nAverage Marks of Students: {avg:.2f}\n")


# Main Menu
while True:

    print("===== Student Record Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Calculate Average Marks")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        average_marks()

    elif choice == "7":
        print("Exiting Program...")
        break

    else:
        print("Invalid choice! Please try again.\n")