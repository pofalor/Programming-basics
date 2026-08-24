import random
length = int(input("Введите длину списка: "))

generated = []

for i in range(length):
    generated.append(random.randint(-5, 5))

minValue = min(generated)
result = []
isMinExpected = False
for i in generated:
    if(isMinExpected):
        if(i < 0):
            continue
        else:
            isMinExpected = False
    if(i == minValue):
        isMinExpected = True
    result.append(i)
    
        
print(f"Сгенерированный список: {generated}")    
print(f"Результирующий список: {result}")    
