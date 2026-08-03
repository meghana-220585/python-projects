while True:
    a = int(input("Enter number 1: "))
    b = int(input("Enter number 2: "))

    oper = input("Enter the operator (+,-,*,/,%): ")

    if oper == "+":
        result = a + b
        print(f"Addition of {a} and {b} = {result}")

    elif oper == "-":
        result = a - b
        print(f"Subtraction of {a} and {b} = {result}")

    elif oper == "*":
        result = a * b
        print(f"Multiplication of {a} and {b} = {result}")

    elif oper == "/":
        result = a / b
        print(f"Division of {a} and {b} = {result}")

    elif oper == "%":
        result = a % b
        print(f"Remainder of {a} and {b} = {result}")

    else:
        print("Invalid operator!")

    choice = input("Do you want to continue (y/n): ")

    if choice == "n":
        print("Exiting the program...")
        break