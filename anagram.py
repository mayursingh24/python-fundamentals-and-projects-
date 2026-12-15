def is_anagram(w1, w2):
    return sorted(w1.lower()) == sorted(w2.lower())

w1 = input("Enter first word: ")
w2 = input("Enter second word: ")

if is_anagram(w1, w2):
    print("They are anagrams")
else:
    print("They are not anagrams")
