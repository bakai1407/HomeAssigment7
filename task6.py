d = {'a': 1, 'b': 2, 'c': 3}

new_d = {}

for key in d:
    new_d[d[key]] = key

print(new_d)