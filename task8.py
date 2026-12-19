text = input("Enter words: ")

words = text.split()

d = {}

for word in words:
    length = len(word)

    if length in d:
        d[length].append(word)
    else:
        d[length] = [word]

print(d)