def count_characters(text):
    """Count vowels, consonants, digits, and spaces in a string."""
    vowels = set("aeiouAEIOU")
    vowel_count = 0
    consonant_count = 0
    digit_count = 0
    space_count = 0

    for ch in text:
        if ch in vowels:
            vowel_count += 1
        elif ch.isalpha():
            consonant_count += 1
        elif ch.isdigit():
            digit_count += 1
        elif ch.isspace():
            space_count += 1

    return vowel_count, consonant_count, digit_count, space_count


if __name__ == "__main__":
    sentence = input("Enter a string: ")
    v, c, d, s = count_characters(sentence)
    print(f"Vowels: {v}, Consonants: {c}, Digits: {d}, Spaces: {s}")
