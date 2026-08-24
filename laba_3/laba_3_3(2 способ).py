#отлчиаются способы тем, что в первом если есть
# несколко элементов со значением минимального,
# то заменятся все, во втором способе только
# первое вхождение

import random

length = int(input("Введите длину списка: "))

generated = []

for i in range(length):
    generated.append(random.randint(-5, 5))

print(f"Сгенерированный список: {generated}")
minValue = min(generated)
divideIndex = generated.index(minValue) + 1
#всё, что перед минимальным значением, включая его
listPart1 = generated[:divideIndex]
#всё, что после мин. значения
listPart2 = generated[divideIndex:]
resPart2 = []
isMinusRowEnded = False
for i in listPart2:
    if not isMinusRowEnded:
        if(i < 0):
            continue
        else:
            isMinusRowEnded = True
    resPart2.append(i)

result = listPart1 + resPart2
print(f"Результирующий список: {result}")


