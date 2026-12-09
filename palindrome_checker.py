def is_palindrome(text):
    """Check whether a string or number is a palindrome."""
    cleaned = str(text).strip().lower()
    return cleaned == cleaned[::-1]


if __name__ == "__main__":
    user_input = input("Enter a word or number: ")
    if is_palindrome(user_input):
        print(f"'{user_input}' is a palindrome.")
    else:
        print(f"'{user_input}' is not a palindrome.")
