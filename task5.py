text1 = input("Enter first string: ")
text2 = input("Enter second string: ")

d1 = {}
d2 = {}

for char in text1:
    if char in d1:
        d1[char] += 1
    else:
        d1[char] = 1

for char in text2:
    if char in d2:
        d2[char] += 1
    else:
        d2[char] = 1

if d1 == d2:
    print("Anagram")
else:
    print("Not Anagram")