def analyze_numbers(numbers):
    """Return min, max, total sum, and average for a non-empty list of numbers."""
    if not numbers:
        raise ValueError("List of numbers cannot be empty.")
    minimum = min(numbers)
    maximum = max(numbers)
    total = sum(numbers)
    average = total / len(numbers)
    return minimum, maximum, total, average


if __name__ == "__main__":
    raw = input("Enter numbers separated by spaces: ")
    nums = [float(x) for x in raw.split()]
    minimum, maximum, total, average = analyze_numbers(nums)
    print(f"Min: {minimum}, Max: {maximum}, Sum: {total}, Average: {average:.2f}")
