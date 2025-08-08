# Function to perform multiplication
def multiply_numbers(num1, num2):
    return num1 * num2

# Main program
def main():
    # Ask the user for input
    number1 = float(input("Enter the first number: "))
    number2 = float(input("Enter the second number: "))
    operation = input("Enter the operation (* for multiplication): ")

    # Check if the operation is multiplication
    if operation == '*':
        result = multiply_numbers(number1, number2)
        print(f"{number1} * {number2} = {result}")
    else:
        print("Invalid operation. Please use * for multiplication.")

# Run the program
if __name__ == "__main__":
    main()
