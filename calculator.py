def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        print("Division by zero is not possible")
    else:
        return a / b


while True:
    print("\n--- SIMPLE CALCULATOR ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 5:
        print("Exiting calculator...")
        break

    if choice >= 1 and choice <= 4:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if choice == 1:
            print("Result:", add(a, b))

        elif choice == 2:
            print("Result:", subtract(a, b))

        elif choice == 3:
            print("Result:", multiply(a, b))

        elif choice == 4:
            result = divide(a, b)
            if result is not None:
                print("Result:", result)

    else:
        print("Invalid choice! Try again.")