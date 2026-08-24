import math
n = int(input("Введите n: "))
x = float(input("Введите x (|x| > 1): "))
result = 1/x
x2 = x**2
helper = 3
helperx = x
if (n>0 and math.fabs(x) > 1):
    for i in range(1,n):
        helperx = helperx * x2
        result += 1/(helper * helperx)
        helper+=2
        
    result = result*2;           
    print(f"Сумма ряда: {result}")
                       
elif(n<0):
    print(f"Введено неверное значение n: {n}")
elif(math.fabs(x) <= 1):
    print(f"Введено неверное значение x: {x}")
else:
    print("Неизвестная ошибка")
