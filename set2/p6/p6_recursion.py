
# Full Name: MARICRIS PANUYAS
# Section: IV-BSIT C
# Activity: P6 - Recursion Toolkit

# Base case: n is 0 or 1.
# Recursive call: factorial(n - 1).
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# Base case: n is 0 or 1.
# Recursive call: fibonacci(n - 1) + fibonacci(n - 2).
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: n is 0.
# Recursive call: sum_numbers(n - 1).
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# Base case: list is empty or target is found.
# Recursive call: search(items[1:], target).
def search(items, target):
    if not items:
        return False

    if items[0] == target:
        return True

    return search(items[1:], target)


# Main program
def main():
    while True:
        print("\n" + "=" * 45)
        print("          RECURSION TOOLKIT")
        print("=" * 45)
        print("Name: MARICRIS PANUYAS")
        print("Section: IV-BSIT C")
        print("Activity: P6")
        print("=" * 45)
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum of Numbers")
        print("4. Recursive Search")
        print("5. Exit")
        print("=" * 45)

        choice = input("Enter your choice: ").strip()

        try:
            if choice in ("1", "2", "3"):
                n = int(input("Enter a number: "))

                if n < 0 or n > 500:
                    print("Enter a number from 0 to 500.")
                    continue

                if choice == "1":
                    print(f"Factorial of {n}: {factorial(n)}")

                elif choice == "2":
                    if n > 30:
                        print("Maximum Fibonacci input is 30.")
                        continue

                    sequence = [fibonacci(i) for i in range(n)]

                    print(f"Fibonacci number F({n}): {fibonacci(n)}")
                    print("Sequence:", sequence)

                elif choice == "3":
                    print(f"Sum from 1 to {n}: {sum_numbers(n)}")

            elif choice == "4":
                items = input("Enter items separated by spaces: ").split()
                target = input("Enter value to search: ").strip()

                if len(items) > 500:
                    print("Maximum of 500 items allowed.")
                    continue

                result = search(items, target)
                print("Search result:", result)

                if result:
                    print("Value found!")
                else:
                    print("Value not found.")

            elif choice == "5":
                print("Thank you for using the program!")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError:
            print("Invalid input. Please enter a whole number.")


if __name__ == "__main__":
    main()
