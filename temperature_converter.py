def celsius_to_fahrenheit(celsius):
    """Convert temperature from Celsius to Fahrenheit."""
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit):
    """Convert temperature from Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


if __name__ == "__main__":
    choice = input("Convert from (C)elsius or (F)ahrenheit? ").strip().upper()
    temp = float(input("Enter temperature value: "))
    if choice == "C":
        print(f"{temp}°C = {celsius_to_fahrenheit(temp):.2f}°F")
    elif choice == "F":
        print(f"{temp}°F = {fahrenheit_to_celsius(temp):.2f}°C")
    else:
        print("Invalid choice. Please enter 'C' or 'F'.")
