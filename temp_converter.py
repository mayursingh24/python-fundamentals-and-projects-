def c_to_f(c):
    return (c * 9 / 5) + 32

def f_to_c(f):
    return (f - 32) * 5 / 9

choice = input("Convert to (F)ahrenheit or (C)elsius? ").upper()
temp = float(input("Enter temperature: "))

if choice == "F":
    print("Temperature in Fahrenheit:", c_to_f(temp))
elif choice == "C":
    print("Temperature in Celsius:", f_to_c(temp))
else:
    print("Invalid choice")
