Student = []


def add_student():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    mark = int(input("Enter Mark: "))

    student = {
        "Name": name,
        "Age": age,
        "Mark": mark
    }

    Student.append(student)
    print("Student added successfully!")


def show_students():
    if len(Student) == 0:
        print("No students found.")
    else:
        print("\n--- Student Details ---")

        for s in Student:
            print("Name:", s["Name"])
            print("Age:", s["Age"])
            print("Mark:", s["Mark"])
            print("-----------------------")


def search_student():
    find = input("Enter Name to search: ")

    found = False

    for s in Student:
        if s["Name"].lower() == find.lower():
            print("\nStudent Found!")
            print("Name:", s["Name"])
            print("Age:", s["Age"])
            print("Mark:", s["Mark"])
            found = True
            break

    if not found:
        print("Student not found.")


def delete_student():
    find = input("Enter Name to delete: ")

    found = False

    for s in Student:
        if s["Name"].lower() == find.lower():
            Student.remove(s)
            print("Student deleted successfully!")
            found = True
            break

    if not found:
        print("Student not found.")


while True:

    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_student()

    elif choice == 2:
        show_students()

    elif choice == 3:
        search_student()

    elif choice == 4:
        delete_student()

    elif choice == 5:
        print("Thank you!")
        break

    else:
        print("Invalid choice.")
    

