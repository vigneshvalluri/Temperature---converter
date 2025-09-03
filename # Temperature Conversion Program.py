# Temperature Conversion Program

def convert_temperature(value, unit):
    unit = unit.lower()

    if unit == "celsius" or unit == "c":
        fahrenheit = (value * 9/5) + 32
        kelvin = value + 273.15
        return f"{value}°C = {fahrenheit:.2f}°F = {kelvin:.2f}K"

    elif unit == "fahrenheit" or unit == "f":
        celsius = (value - 32) * 5/9
        kelvin = celsius + 273.15
        return f"{value}°F = {celsius:.2f}°C = {kelvin:.2f}K"

    elif unit == "kelvin" or unit == "k":
        celsius = value - 273.15
        fahrenheit = (celsius * 9/5) + 32
        return f"{value}K = {celsius:.2f}°C = {fahrenheit:.2f}°F"

    else:
        return "Invalid unit! Please enter Celsius, Fahrenheit, or Kelvin."


# User Input
try:
    temp_value = float(input("Enter the temperature value: "))
    temp_unit = input("Enter the unit (Celsius/Fahrenheit/Kelvin): ")
    print(convert_temperature(temp_value, temp_unit))
except ValueError:
    print("Invalid input! Please enter a numeric value.")
