
# UNIT CONVERTER TOOL USING PYTHON

# Length Conversion
def length_converter():
    print("\n--- Length Converter ---")
    print("1. Meter to Kilometer")
    print("2. Kilometer to Meter")

    choice = int(input("Enter your choice: "))
    value = float(input("Enter the value: "))

    if choice == 1:
        result = value / 1000
        print("Result:", result, "Kilometers")
    elif choice == 2:
        result = value * 1000
        print("Result:", result, "Meters")
    else:
        print("Invalid choice!")


# Weight Conversion
def weight_converter():
    print("\n--- Weight Converter ---")
    print("1. Kilogram to Gram")
    print("2. Gram to Kilogram")

    choice = int(input("Enter your choice: "))
    value = float(input("Enter the value: "))

    if choice == 1:
        result = value * 1000
        print("Result:", result, "Grams")
    elif choice == 2:
        result = value / 1000
        print("Result:", result, "Kilograms")
    else:
        print("Invalid choice!")


# Temperature Conversion
def temperature_converter():
    print("\n--- Temperature Converter ---")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")

    choice = int(input("Enter your choice: "))
    value = float(input("Enter the value: "))

    if choice == 1:
        result = (value * 9 / 5) + 32
        print("Result:", result, "Fahrenheit")
    elif choice == 2:
        result = (value - 32) * 5 / 9
        print("Result:", result, "Celsius")
    else:
        print("Invalid choice!")


# Main Program
while True:
    print("\n===== UNIT CONVERTER TOOL =====")
    print("1. Length Conversion")
    print("2. Weight Conversion")
    print("3. Temperature Conversion")
    print("4. Exit")

    option = int(input("Enter your option: "))

    if option == 1:
        length_converter()

    elif option == 2:
        weight_converter()

    elif option == 3:
        temperature_converter()

    elif option == 4:
        print("Thank you for using Unit Converter!")
        break

    else:
        print("Invalid option! Please try again.")
