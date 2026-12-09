def print_multiplication_table(n, limit=10):
    """Print the multiplication table of n up to limit."""
    for i in range(1, limit + 1):
        print(f"{n} x {i} = {n * i}")


if __name__ == "__main__":
    num = int(input("Enter a number for multiplication table: "))
    print_multiplication_table(num)
