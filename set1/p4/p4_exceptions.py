# Name: Marielle Caampued
# Section: IV-BSIT A
# Activity: P4: Safe Menu Program
# Date: November 29, 2026

def divide_numbers():
    try:
        first = float(input("Enter the first number: "))
        second = float(input("Enter the second number: "))
        result = first / second
    except ValueError:
        print("Error: Please enter numbers only.")
    except ZeroDivisionError:
        print("Error: You cannot divide by zero.")
    else:
        # runs only if no error happened
        print("Result:", first, "/", second, "=", round(result, 2))
    finally:
        # always runs, error or not
        print("Division finished.")


def open_file():
    file_name = input("Enter the file name (example: sample.txt): ")
    try:
        file = open(file_name, "r")
    except FileNotFoundError:
        print("Error: The file", file_name, "was not found.")
    else:
        print("\n--- File contents ---")
        print(file.read())
        file.close()
    finally:
        print("Open file finished.")


def main():
    while True:
        print("\n=== Safe Menu Program ===")
        print("1. Divide two numbers")
        print("2. Open a file")
        print("3. Exit")
        choice = input("Choose 1-3: ")

        if choice == "1":
            divide_numbers()
        elif choice == "2":
            open_file()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


main()