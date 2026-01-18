import sys

def main():
    if len(sys.argv) != 4:
        print("Usage: python calculator.py <num1> <num2> <operation>")
        print("Example: python calculator.py 10 5 add")
        sys.exit(1)

    num1 = float(sys.argv[1])
    num2 = float(sys.argv[2])
    operation = sys.argv[3].lower()

    if operation == "add":
        result = num1 + num2
    elif operation == "sub":
        result = num1 - num2
    elif operation == "mul":
        result = num1 * num2
    elif operation == "div":
        if num2 == 0:
            print("Error: Division by zero")
            sys.exit(1)
        result = num1 / num2
    else:
        print("Invalid operation. Use add | sub | mul | div")
        sys.exit(1)

    print(f"Result: {result}")

if __name__ == "__main__":
    main()
