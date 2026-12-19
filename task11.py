text = input("Enter a string: ")

d = {'vowels': 0, 'consonants': 0}

for char in text:
    if char in "aeiou":
        d['vowels'] += 1
    elif char.isalpha():
        d['consonants'] += 1

print(d)