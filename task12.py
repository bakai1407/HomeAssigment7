text = input("Enter expression: ")

d = {
    'one': 1,
    'two': 2,
    'three': 3,
    'four': 4,
    'five': 5
}

words = text.split()

total = 0

for word in words:
    if word in d:
        total += d[word]

print(total)