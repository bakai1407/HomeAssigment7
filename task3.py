text = input("Enter a string: ")

d = {}

for char in text:
    if char in d:
        d[char] += 1
    else:
        d[char] = 1

most = max(d, key=d.get)

print(most)