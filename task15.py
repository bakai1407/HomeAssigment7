n = int(input())

d = {}

for i in range(n):
    student_id, name, major, gpa = input().split()

    d[student_id] = [name, major, float(gpa)]

for student_id in d:
    print(student_id + ":", d[student_id])