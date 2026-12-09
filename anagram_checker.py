def are_anagrams(word1, word2):
    """Check whether two strings are anagrams (ignoring spaces and case)."""
    clean1 = sorted(word1.replace(" ", "").lower())
    clean2 = sorted(word2.replace(" ", "").lower())
    return clean1 == clean2


if __name__ == "__main__":
    first = input("Enter first word or phrase: ")
    second = input("Enter second word or phrase: ")
    if are_anagrams(first, second):
        print(f"'{first}' and '{second}' are anagrams.")
    else:
        print(f"'{first}' and '{second}' are not anagrams.")
