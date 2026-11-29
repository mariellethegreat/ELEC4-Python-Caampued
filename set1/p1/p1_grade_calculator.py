# Name: Marielle Caampued
# Section: IV-BSIT A
# Activity: P1 - Student Grade Calculator
# Date: November 29, 2026

PASSING_AVERAGE = 75  # global variable


def get_valid_grade():
    """Keep asking until the user enters a number from 0 to 100."""
    while True:
        text = input("Enter a grade (0-100): ")
        try:
            grade = float(text)
        except ValueError:
            print("Invalid. Please enter a number.")
            continue
        if grade >= 0 and grade <= 100:
            return grade
        print("Invalid. The grade must be from 0 to 100.")


def enter_grades():
    """Ask for 3 grades and return them as a list."""
    grades = []
    for i in range(3):
        print("Grade", i + 1)
        grades.append(get_valid_grade())
    return grades


def compute_average(grades):
    return sum(grades) / len(grades)


def get_highest(grades):
    return max(grades)


def get_lowest(grades):
    return min(grades)


def get_status(average):
    if average >= PASSING_AVERAGE:
        return "PASSED"
    return "FAILED"


def main():
    grades = []  # local variable
    while True:
        print("\n=== Student Grade Calculator ===")
        print("1. Enter grades")
        print("2. View results")
        print("3. Exit")
        choice = input("Choose 1-3: ")

        if choice == "1":
            grades = enter_grades()
        elif choice == "2":
            if len(grades) == 0:
                print("No grades yet. Choose 1 first.")
            else:
                average = compute_average(grades)
                print("\n--- Results ---")
                print("Average:", round(average, 2))
                print("Highest:", get_highest(grades))
                print("Lowest:", get_lowest(grades))
                print("Status:", get_status(average))
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1, 2, or 3.")


main()

# A local variable is created inside a function and can only be used inside that function.
# In my program, "grades" in main() is local, so other functions can only use it if I pass it in as a parameter.
# A global variable is created outside of all functions and can be used anywhere in the file.
# In my program, PASSING_AVERAGE is global, so get_status() can use it without receiving it as a parameter.