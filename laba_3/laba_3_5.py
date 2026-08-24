import random
n = int(input("Введите количество строк: "))
m = int(input("Введите количество столбцов: "))

generated = []
strgen = ''
for i in range(n):
    line = []
    for a in range(m):
        line.append(random.randint(-5, 5))
    generated.append(line)
for i in generated:
    for a in i:
        strgen += f"{a} "
    strgen += "\r\n"


print(f"Сгенерированный список:\r\n{strgen}")

strres = ''
result = []
for i in generated:
    line = []
    for a in i:
        if a < 0:
            a = abs(a)
        line.append(a)
    result.append(line)
    
for i in result:
        for a in i:
            strres += f"{a} "
        strres += "\r\n"
        
print(f"Результирующий список:\r\n{strres}")
