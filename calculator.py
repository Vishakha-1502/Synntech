def calculator():
    print("=== Command Line Calculator ===")
    print("Operations: +  -  *  /")
    print("Type 'exit' to quit\n")

    while True:
        try:
            # Take input from user
            num1 = input("Enter first number: ")
            if num1.lower() == 'exit':
                break
            num1 = float(num1)

            operator = input("Enter operator (+, -, *, /): ")
            if operator.lower() == 'exit':
                break

            num2 = input("Enter second number: ")
            if num2.lower() == 'exit':
                break
            num2 = float(num2)

            # Perform calculation
            if operator == '+':
                result = num1 + num2
            elif operator == '-':
                result = num1 - num2
            elif operator == '*':
                result = num1 * num2
            elif operator == '/':
                if num2 == 0:
                    print("❌ Error: Division by zero is not allowed\n")
                    continue
                result = num1 / num2
            else:
                print("❌ Invalid operator! Try again.\n")
                continue

            # Display result
            print(f"✅ Result: {result}\n")

        except ValueError:
            print("❌ Invalid input! Please enter numeric values.\n")

# Run calculator
calculator()