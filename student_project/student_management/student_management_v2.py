import json
from ai_model import predict_result

students = {}

def load_students():
    global students
    try:
        file = open("students.json", "r")

        students = json.load(file)

        file.close()

    except FileNotFoundError:
        students={}


def save_students():
    file = open("students.json", "w")

    json.dump(students, file, indent=4)

    file.close()


def add_student():
    name = input("Enter student name: ")

    maths_marks = int(input("Enter maths marks: "))
    science_marks=int(input("Enter science marks: "))
    english_marks=int(input("Enter english marks: "))

    students[name] = {
        "Maths": maths_marks,
        "Science": science_marks,
        "English": english_marks
    }

    print("Student added successfully!")


def view_students():
    if len(students) == 0:
        print("No students added yet")
    else:
        print("\nStudent details:\n")

        for name, subjects in students.items():
            
            print("Name:",name)

            total = 0

            for subject, marks in subjects.items():
                print(subject ,":",marks)
                total += marks

            average = total/len(subjects)

            print("Total:",total)
            print("Average:",round(average, 2))
            print("---------------------")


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
       subject = input("Enter subject (Maths/Science/English): ").title()

       if subject in students[name]:
           new_mark=int(input("Enter new marks: "))
           students[name][subject]= new_mark
           print("New marks updated successfully!")

       else:
           print("Subject not found")
           
    else:
        print("Student not found")


def search_student():
    name = input("Enter student name to search: ")

    if name in students:
        
        print("\nStudent Details")
        print("Name:",name)

        total = 0

        for subject,marks in students[name].items():
            print(subject,":",marks)
            total += marks

        average = total/len(students[name])

        print("Total:",total)
        print("Average:",round(average,2))

    else:
        print("Student not found")

def find_topper():
    topper = ""
    highest_average = 0

    for name, subjects in students.items():
        total = sum(subjects.values())
        average = total / len(subjects)

        if average > highest_average:
            highest_average = average
            topper = name

    print("\n🏆 Class Topper")
    print("Name:", topper)
    print("Average:", round(highest_average, 2))

load_students()

while True:
    print("\nStudent Marks Management System")
    print("1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Update Marks")
    print("5. Search Student")
    print("6. AI prediction")
    print("7. Find Topper")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
        save_students()

    elif choice == "2":
        view_students()

    elif choice == "3":
        delete_student()
        save_students()

    elif choice == "4":
        update_marks()
        save_students()

    elif choice == "5":
        search_student()

    elif choice == "6":
        name = input("Enter student name: ")

        if name in students:
            maths = students[name]["Maths"]
            science = students[name]["Science"]
            english = students[name]["English"]

            result = predict_result(maths, science, english)

            total = maths + science + english
            average = total / 3

            print("\n========== AI REPORT ==========")
            print("Student   :", name)
            print("Maths     :", maths)
            print("Science   :", science)
            print("English   :", english)
            print("Total     :", total)
            print("Average   :", round(average, 2))
            print("Prediction:", result)

            if average >= 90:
                performance = "Excellent ⭐⭐⭐⭐⭐"
            elif average >= 75:
                performance = "Good ⭐⭐⭐⭐"
            elif average >= 60:
                performance = "Average ⭐⭐⭐"
            else:
                performance = "Needs Improvement ⭐⭐"

            print("Performance:", performance)
            print("===============================")

        else:
            print("Student not found!")

    elif choice == "7":
        find_topper()

    elif choice == "8":
        print("Thank you")
        break

    else:
        print("Invalid choice")

