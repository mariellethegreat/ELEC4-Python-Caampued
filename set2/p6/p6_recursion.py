# Name: Marielle Caampued
# Section: IV-BSIT A
# Activity: P6 - Recursion Toolkit
# Date: December 6, 2026

# P6: Recursion Toolkit
# A recursive function calls itself. It needs a base case (when to stop)
# and a recursive call (the function calling itself with a smaller problem).


# Base case: n is 0 or 1, return 1.
# Recursive call: n * factorial(n - 1)
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# Base cases: n is 1 (return 0) or n is 2 (return 1).
# Recursive call: fibonacci(n - 1) + fibonacci(n - 2)
# (The sequence is 0, 1, 1, 2, 3, 5, 8... and n counts from 1.)
def fibonacci(n):
    if n == 1:
        return 0
    if n == 2:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: n is 0, return 0.
# Recursive call: n + sum_numbers(n - 1)
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# Base cases: the list is empty (return False) or the first item matches (return True).
# Recursive call: search(items[1:], target), which checks the rest of the list.
def search(items, target):
    if len(items) == 0:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


def get_whole_number(prompt, minimum, maximum):
    """Ask until the user enters a whole number between minimum and maximum."""
    while True:
        try:
            number = int(input(prompt))
        except ValueError:
            print("Invalid. Please enter a whole number.")
            continue
        if number >= minimum and number <= maximum:
            return number
        print("Please enter a number from", minimum, "to", maximum)


def main():
    while True:
        print("\n=== Recursion Toolkit ===")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum of 1 to n")
        print("4. Search a list")
        print("5. Exit")
        choice = input("Choose 1-5: ")

        if choice == "1":
            n = get_whole_number("Enter n (0-500): ", 0, 500)
            print(str(n) + "! =", factorial(n))
        elif choice == "2":
            n = get_whole_number("Enter n (1-30): ", 1, 30)
            print("Fibonacci number", n, "=", fibonacci(n))
            print("First", n, "terms:")
            for i in range(1, n + 1):  # a loop here is fine, it is not inside fibonacci()
                print(fibonacci(i), end=" ")
            print()
        elif choice == "3":
            n = get_whole_number("Enter n (0-500): ", 0, 500)
            print("Sum of 1 to", n, "=", sum_numbers(n))
        elif choice == "4":
            items = input("Enter the items separated by spaces: ").split()
            target = input("Enter the value to search for: ").strip()
            print("List:", items)
            print("Found:", search(items, target))
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1 to 5.")


main()