# Name: Marielle Caampued
# Section: IV-BSIT A
# Activity: P5 - Student Information File System
# Date: December 6, 2026

FILE_NAME = "students.txt"


def load_students():
    """Read students.txt and return a list of student dictionaries."""
    students = []
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                parts = line.split("|")
                try:
                    students.append({
                        "id": parts[0],
                        "name": parts[1],
                        "course": parts[2],
                        "average": float(parts[3]),
                    })
                except (IndexError, ValueError):
                    print("Skipped a damaged line:", line)
    except FileNotFoundError:
        print("No students.txt yet. Starting with an empty list.")
    return students


def save_students(students):
    """Write all students to students.txt (this replaces the old file contents)."""
    with open(FILE_NAME, "w") as file:
        for s in students:
            file.write(s["id"] + "|" + s["name"] + "|" + s["course"] + "|" + str(s["average"]) + "\n")


def get_text(prompt):
    """Ask until the user types something (not empty)."""
    while True:
        text = input(prompt).strip().replace("|", "")  # | is used to separate fields
        if text != "":
            return text
        print("This cannot be empty.")


def get_valid_average(prompt):
    """Ask until the user types a number from 0 to 100."""
    while True:
        try:
            average = float(input(prompt))
        except ValueError:
            print("Invalid. Please enter a number.")
            continue
        if average >= 0 and average <= 100:
            return average
        print("Invalid. The average must be from 0 to 100.")


def find_student(students, student_id):
    """Return the student with this ID, or None if not found."""
    for s in students:
        if s["id"].lower() == student_id.lower():
            return s
    return None


def add_student(students):
    student_id = get_text("Enter student ID: ")
    if find_student(students, student_id) is not None:
        print("A student with that ID already exists. Not added.")
        return
    name = get_text("Enter full name: ")
    course = get_text("Enter course/section: ")
    average = get_valid_average("Enter general average (0-100): ")
    students.append({"id": student_id, "name": name, "course": course, "average": average})
    save_students(students)
    print(name, "was added and saved.")


def display_students(students):
    if len(students) == 0:
        print("No records yet.")
        return
    print("\n--- Student Records ---")
    for s in students:
        print(s["id"], "|", s["name"], "|", s["course"], "|", s["average"])
    print("Total records:", len(students))


def search_student(students):
    student_id = input("Enter student ID to search: ").strip()
    s = find_student(students, student_id)
    if s is None:
        print("Student not found.")
    else:
        print("\nID     :", s["id"])
        print("Name   :", s["name"])
        print("Course :", s["course"])
        print("Average:", s["average"])


def update_student(students):
    student_id = input("Enter student ID to update: ").strip()
    s = find_student(students, student_id)
    if s is None:
        print("Student not found.")
        return
    print("Press Enter to keep the current value.")

    name = input("Full name (" + s["name"] + "): ").strip().replace("|", "")
    if name != "":
        s["name"] = name

    course = input("Course/section (" + s["course"] + "): ").strip().replace("|", "")
    if course != "":
        s["course"] = course

    average = input("General average (" + str(s["average"]) + "): ").strip()
    if average != "":
        try:
            new_average = float(average)
            if new_average >= 0 and new_average <= 100:
                s["average"] = new_average
            else:
                print("Average must be from 0 to 100. Keeping the old average.")
        except ValueError:
            print("Invalid number. Keeping the old average.")

    save_students(students)
    print("Record updated and saved.")


def main():
    students = load_students()
    while True:
        print("\n=== Student Information File System ===")
        print("1. Add student")
        print("2. Display all students")
        print("3. Search by ID")
        print("4. Update a student")
        print("5. Exit")
        choice = input("Choose 1-5: ")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1 to 5.")


main()