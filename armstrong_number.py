def is_armstrong(n):
    """Check whether a non-negative integer n is an Armstrong number."""
    if n < 0:
        return False
    digits = str(n)
    power = len(digits)
    total = sum(int(d) ** power for d in digits)
    return total == n


if __name__ == "__main__":
    num = int(input("Enter a non-negative integer: "))
    if is_armstrong(num):
        print(f"{num} is an Armstrong number.")
    else:
        print(f"{num} is not an Armstrong number.")
