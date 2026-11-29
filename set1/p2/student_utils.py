# Name: Marielle Caampued
# Section: IV-BSIT A
# Activity: P2 - Custom Module: student_utils
# Date: November 29, 2026

PASSING_AVERAGE = 75


def compute_average(grades):
    return sum(grades) / len(grades)


def get_status(average):
    if average >= PASSING_AVERAGE:
        return "PASSED"
    return "FAILED"


def get_highest(grades):
    return max(grades)


def get_lowest(grades):
    return min(grades)


# This part runs only when I run student_utils.py directly.
# It does NOT run when another file imports this module.
if __name__ == "__main__":
    test_grades = [80, 90, 70]
    print("Testing student_utils...")
    print("Average:", compute_average(test_grades))
    print("Status:", get_status(compute_average(test_grades)))