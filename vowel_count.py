def count_vowels(text):
    vowels = "aeiouAEIOU"
    v = 0
    c = 0
    for ch in text:
        if ch.isalpha():
            if ch in vowels:
                v += 1
            else:
                c += 1
    return v, c

s = input("Enter a string: ")
vowels, consonants = count_vowels(s)
print("Vowels:", vowels)
print("Consonants:", consonants)
