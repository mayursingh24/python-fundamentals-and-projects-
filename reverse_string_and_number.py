def reverse_string(text):
    """Return the reversed version of a string."""
    return text[::-1]


def reverse_number(n):
    """Return the reversed integer, preserving the sign."""
    sign = -1 if n < 0 else 1
    reversed_digits = int(str(abs(n))[::-1])
    return sign * reversed_digits


if __name__ == "__main__":
    text = input("Enter a string to reverse: ")
    print(f"Reversed string: {reverse_string(text)}")

    num = int(input("Enter an integer to reverse: "))
    print(f"Reversed number: {reverse_number(num)}")
