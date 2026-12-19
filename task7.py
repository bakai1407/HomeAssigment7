d1 = {'a': 1, 'b': 2}
d2 = {'b': 3, 'c': 4}

d3 = {}

for key in d1:
    d3[key] = d1[key]

for key in d2:
    d3[key] = d2[key]

print(d3)