import json

students = {}

def add_student():
    sid = input("Enter Student ID: ")
    if sid in students:
        print("ID already exists!")
        return

    name = input("Enter Name: ")
    grade = input("Enter Grade: ")

    students[sid] = {
        "name": name,
        "grade": grade
    }
    print("Student added successfully!")

def view_students():
    if not students:
        print("No records found.")
        return

    print("\nStudent Records:")
    for sid, details in students.items():
        print(f"ID: {sid}, Name: {details['name']}, Grade: {details['grade']}")

def update_student():
    sid = input("Enter Student ID to update: ")

    if sid not in students:
        print("Student not found!")
        return

    students[sid]["name"] = input("Enter New Name: ")
    students[sid]["grade"] = input("Enter New Grade: ")

    print("Student updated successfully!")

def delete_student():
    sid = input("Enter Student ID to delete: ")

    if sid in students:
        del students[sid]
        print("Student deleted successfully!")
    else:
        print("Student not found!")

def save_data():
    with open("students.json", "w") as file:
        json.dump(students, file)
    print("Data saved successfully!")

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Save Data")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        save_data()
    elif choice == "6":
        print("Exiting...")
        break
    else:
        print("Invalid choice!")