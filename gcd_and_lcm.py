def gcd(a, b):
    """Calculate the Greatest Common Divisor (GCD) of two integers."""
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a


def lcm(a, b):
    """Calculate the Least Common Multiple (LCM) of two integers."""
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)


if __name__ == "__main__":
    num1 = int(input("Enter first integer: "))
    num2 = int(input("Enter second integer: "))
    print(f"GCD of {num1} and {num2} is {gcd(num1, num2)}")
    print(f"LCM of {num1} and {num2} is {lcm(num1, num2)}")
