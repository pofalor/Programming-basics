import random
generated = []
a = 3
b = 5
c = 7
x1 = 0
x2 = 0
x3 = 0
maximum = 0
for i in range(a):
    line = []
    for k in range(b):
        line2 = []
        for j in range(c):
            line2.append(random.randint(-5, 5))
        line.append(line2)
    generated.append(line)

print(f"Сгенерированный список: {generated}")

for i in generated:
    for j in i:
        if max(j) > maximum:
            maximum = max(j)
            x1 = generated.index(i)
            x2 = i.index(j)
            x3 = j.index(maximum)

print(f"Максимальное значение: {maximum}")
print(f"Индексы : [{x1}][{x2}][{x3}]")

