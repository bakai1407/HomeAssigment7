n = int(input("Enter number of subjects: "))

d = {}

for i in range(n):
    key = input()
    value = int(input())
    d[key] = value

print(d)

max_key = max(d, key=d.get)

print(max_key)