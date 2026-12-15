def even_odd(n):
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"

def sum_of_digits(n):
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total

n = int(input("Enter a number: "))
print(f"{n} is {even_odd(n)}")
print(f"Sum of digits: {sum_of_digits(n)}")
