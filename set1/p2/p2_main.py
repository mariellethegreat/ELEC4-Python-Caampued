# Name: Marielle Caampued
# Section: IV-BSIT A
# Activity: P2 - Custom Module: student_utils
# Date: November 29, 2026

import student_utils                      # import style 1: import module
from student_utils import get_status      # import style 2: from module import name
import datetime                           # built-in module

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


def main():
    grades = []
    for i in range(3):
        print("Grade", i + 1)
        grades.append(get_valid_grade())

    # import style 1: use module name before the function
    average = student_utils.compute_average(grades)
    highest = student_utils.get_highest(grades)
    lowest = student_utils.get_lowest(grades)

    # import style 2: call the function directly
    status = get_status(average)

    # built-in module: datetime gives the current date and time
    now = datetime.datetime.now()

    print("\n--- Grade Report - Marielle Caampued ---")
    print("Generated on:", now.strftime("%B %d, %Y %I:%M %p"))
    print("Average:", round(average, 2))
    print("Highest:", highest)
    print("Lowest:", lowest)
    print("Status:", status)


main()