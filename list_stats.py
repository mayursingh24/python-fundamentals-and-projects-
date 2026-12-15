def list_stats(nums):
    total = sum(nums)
    avg = total / len(nums)
    return min(nums), max(nums), total, avg

nums = [10, 25, 5, 40, 15]
smallest, biggest, total, avg = list_stats(nums)
print("List:", nums)
print("Min:", smallest)
print("Max:", biggest)
print("Sum:", total)
print("Average:", avg)
