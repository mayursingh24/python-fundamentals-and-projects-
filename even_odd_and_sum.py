def check_even_odd(n):
    """Return whether an integer n is Even or Odd."""
    return "Even" if n % 2 == 0 else "Odd"


def sum_of_digits(n):
    """Calculate the sum of digits of an integer n."""
    return sum(int(d) for d in str(abs(n)))


if __name__ == "__main__":
    num = int(input("Enter an integer: "))
    print(f"{num} is {check_even_odd(num)}.")
    print(f"Sum of digits of {num} is {sum_of_digits(num)}.")
