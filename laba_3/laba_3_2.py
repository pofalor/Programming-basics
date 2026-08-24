import random

length = int(input("Введите длину списка: "))

generated = []

for i in range(length):
    generated.append(random.randint(-5, 5))

print(f"Сгенерированный список: {generated}")
countZero = generated.count(0)
maxValue = max(generated)
indexMaxValue = generated.index(maxValue)
a = 0
for i in range(countZero):
    a += 1
    generated.insert(indexMaxValue + a, 0)

print(f"Результирующий список: {generated}")

