students = {}

def load_students():
    try:
        file = open("students.txt", "r")

        for line in file:
            name, marks = line.strip().split(",")
            students[name] = int(marks)

        file.close()

    except FileNotFoundError:
        pass


def save_students():
    file = open("students.txt", "w")

    for name, marks in students.items():
        file.write(name + "," + str(marks) + "\n")

    file.close()


def add_student():
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))

    students[name] = marks
    print("Student added successfully")


def view_students():
    if len(students) == 0:
        print("No students added yet")
    else:
        print("\nStudent details:")
        total = 0

        for name, marks in students.items():
            if marks >= 50:
                result = "pass"
            else:
                result = "fail"

            print(name, ":", marks, "-", result)
            total = total + marks

        average = total / len(students)
        print("\nAverage marks:", average)


def delete_student():
    name = input("Enter student name to delete: ")

    if name in students:
        del students[name]
        print("Student deleted successfully")
    else:
        print("Student not found")


def update_marks():
    name = input("Enter student name to update: ")

    if name in students:
        new_marks = int(input("Enter new marks: "))
        students[name] = new_marks
        print("Marks updated successfully")
    else:
        print("Student not found")


def search_student():
    name = input("Enter student name to search: ")

    if name in students:
        marks = students[name]

        if marks >= 50:
            result = "pass"
        else:
            result = "fail"

        print(name, ":", marks, "-", result)
    else:
        print("Student not found")


while True:
    print("\nStudent Marks Management System")
    print("1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Update Marks")
    print("5. Search Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        delete_student()

    elif choice == "4":
        update_marks()

    elif choice == "5":
        search_student()

    elif choice == "6":
        print("Thank you")
        break

    else:
        print("Invalid choice")

def find_topper():
    topper = max(students,key=students.get)
    print("Topper: ",topper)
    print("Marks: ",students[topper])