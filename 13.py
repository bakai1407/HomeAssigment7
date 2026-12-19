d = {}

for i in range(4):
    name = input("Enter name: ")
    score = int(input("Enter score: "))
    d[name] = score

for name in d:
    if d[name] >= 60:
        print(name, "Passed")
    else:
        print(name, "Failed")