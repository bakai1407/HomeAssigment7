text = input("Enter words: ")

words = text.split()

d = {}

for word in words:
    letter = word[0]

    if letter in d:
        d[letter].append(word)
    else:
        d[letter] = [word]

print(d)