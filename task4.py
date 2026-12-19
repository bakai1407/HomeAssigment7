text = input("Enter a string: ")

d = {}

for char in text:
    if char in d:
        d[char] += 1
    else:
        d[char] = 1

for char in text:
    if d[char] == 1:
        print(char)
        break