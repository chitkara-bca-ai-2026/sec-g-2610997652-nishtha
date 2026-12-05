def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        print("Cannot divide by zero!")
        return None
    return a / b

def modulus(a, b):
    if b == 0:
        print("Cannot find remainder when dividing by zero!")
        return None
    return a % b

def power(a, exp=2):
    return a ** exp

history = []

def show_history():
    print("\nYour Calculation History:")

    if len(history) == 0:
        print("No calculations done yet.")
    else:
        for item in history:
            print(item)

def main():

    print("Welcome to the Utility Calculator!")

    try:
        a = float(input("\nEnter the first number: "))
        b = float(input("Enter the second number: "))
    except ValueError:
        print("Please enter valid numbers.")
        return

    while True:

        print("\nWhat would you like to do?")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Modulus")
        print("6. Power")
        print("7. View Calculation History")
        print("8. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 1:
                result = add(a, b)
                record = f"{a} + {b} = {result}"

            elif choice == 2:
                result = subtract(a, b)
                record = f"{a} - {b} = {result}"

            elif choice == 3:
                result = multiply(a, b)
                record = f"{a} * {b} = {result}"

            elif choice == 4:
                result = divide(a, b)
                if result is None:
                    continue
                record = f"{a} / {b} = {result}"

            elif choice == 5:
                result = modulus(a, b)
                if result is None:
                    continue
                record = f"{a} % {b} = {result}"

            elif choice == 6:
                exp = input("Enter the exponent (press Enter for square): ")

                if exp == "":
                    result = power(a)
                    record = f"{a} raised to 2 = {result}"
                else:
                    exp = float(exp)
                    result = power(a, exp)
                    record = f"{a} raised to {exp} = {result}"

            elif choice == 7:
                show_history()
                continue

            elif choice == 8:
                print("\nThank you!")
                break

            else:
                print("Invalid choice. Please select from 1 to 8.")
                continue

            print("\nResult:", result)

            history.append(record)

        except ValueError:
            print("Please enter a valid choice.")

if __name__ == "__main__":
    main()
