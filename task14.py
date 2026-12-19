n = int(input())

d = {}

for i in range(n):
    key = input()
    value = input()

    if value == "NONE":
        value = None

    d[key] = value

print(d)

for key in list(d):
    if d[key] == None or d[key] == "":
        del d[key]

print(d)