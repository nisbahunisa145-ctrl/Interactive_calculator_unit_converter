# Project: Interactive Calculator & Unit Converter

# Function to get valid numeric input
def get_number(prompt):
    while True:
        try:
            number = float(input(prompt))
            return number
        except ValueError:
            print("Invalid input! Please enter a valid number.")


# Function for basic arithmetic
def calculator():
    print("\n--- Basic Calculator ---")

    num1 = get_number("Enter first number: ")

    while True:
        operator = input("Enter operator (+, -, *, /): ").strip()

        if operator in ["+", "-", "*", "/"]:
            break
        else:
            print("Invalid operator! Please enter +, -, *, or /.")

    num2 = get_number("Enter second number: ")

    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
            return
        result = num1 / num2

    print("Result:", result)


# Function to convert kilometers to miles
def km_to_miles():
    print("\n--- Kilometers to Miles ---")

    km = get_number("Enter distance in kilometers: ")
    miles = km * 0.621371

    print(f"{km} kilometers = {miles:.2f} miles")


# Function to convert Celsius to Fahrenheit
def celsius_to_fahrenheit():
    print("\n--- Celsius to Fahrenheit ---")

    celsius = get_number("Enter temperature in Celsius: ")
    fahrenheit = (celsius * 9 / 5) + 32

    print(f"{celsius} Celsius = {fahrenheit:.2f} Fahrenheit")


# Main function
def main():
    while True:
        print("\n==============================")
        print(" INTERACTIVE CALCULATOR")
        print("      & UNIT CONVERTER")
        print("==============================")
        print("1. Basic Calculator")
        print("2. Kilometers to Miles")
        print("3. Celsius to Fahrenheit")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            calculator()
        elif choice == "2":
            km_to_miles()
        elif choice == "3":
            celsius_to_fahrenheit()
        elif choice == "4":
            print("Thank you for using the program!")
            break
        else:
            print("Invalid choice! Please enter a number from 1 to 4.")


# Start the program
if __name__ == "__main__":
    main()
