from math_utils import add,subtract,multiply
while True:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print("Choose operation")
    print("1 Add")
    print("2 Subtract")
    print("3 Multiply")

    choice = input("Your choice: ")

    if choice == "1":
        print("Result:", add(a, b))
    elif choice == "2":
        print("Result:", subtract(a, b))
    elif choice == "3":
        print("Result:", multiply(a, b))

    elif choice == "4":
        print("Goodbye")
        break

    else:
        print("Invalid choice")