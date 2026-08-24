a = int(input("Введите A: "))
b = int(input("Введите B (A > B) : "))
if a > b:
    result = a // b
    print("Количество отрезков B, размещенных на отрезке AB равно {result}".format(result = result))
else:
    print("Ошибка, B > A")
