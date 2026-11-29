# Name: Marielle Caampued
# Section: IV-BSIT A
# Activity: P3: Student Record Manager
# Date: November 29, 2026

def clean_name(name):
    """Remove extra spaces and capitalize, so 'juan cruz' becomes 'Juan Cruz'."""
    return " ".join(name.split()).title()


def add_student(students):
    name = clean_name(input("Enter student name to add: "))
    if name == "":
        print("Name cannot be empty.")
    elif name in students:
        print(name, "already exists. Not added.")
    else:
        students.add(name)
        print(name, "was added.")


def remove_student(students):
    name = clean_name(input("Enter student name to remove: "))
    if name in students:
        students.remove(name)
        print(name, "was removed.")
    else:
        print(name, "was not found.")


def search_student(students):
    keyword = input("Enter name or part of a name to search: ").strip().lower()
    if keyword == "":
        print("Please type something to search.")
        return
    found = []  # list of matches
    for name in sorted(students):
        if keyword in name.lower():
            found.append(name)
    if len(found) == 0:
        print("No student found.")
    else:
        print("Found", len(found), "student(s):")
        for name in found:
            print("-", name)


def display_students(students):
    if len(students) == 0:
        print("No students yet.")
        return
    sorted_names = sorted(students)  # sorted() gives a list in A-Z order
    print("\n--- Student List ---")
    number = 1
    for name in sorted_names:
        print(str(number) + ".", name)
        number += 1
    print("Total students:", len(sorted_names))


def main():
    students = set()  # a set does not allow duplicates
    while True:
        print("\n=== Student Record Manager ===")
        print("1. Add student")
        print("2. Remove student")
        print("3. Search student")
        print("4. Display all students")
        print("5. Exit")
        choice = input("Choose 1-5: ")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            remove_student(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            display_students(students)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1 to 5.")


main()

# A list keeps items in order and allows duplicates, while a set has no order and does not allow duplicates.
# I used a set called "students" in main() to store the names, so adding "juan cruz" after "Juan Cruz" cannot create a second copy.
# I used lists in display_students() (the sorted_names list from sorted()) and in search_student() (the found list).
# Lists are good there because the names must be in alphabetical order and shown with numbers.