str = input("Введите последовательно(через запятую) 6 целых десятичных чисел: ")
if(len(str) >= 11):
    arrayStr = str.split(',')
    b = arrayStr[::-1]
    intArr = []
    for i in range(len(arrayStr)):
        intArr.append(int(arrayStr[i]))
    print(f"a = {arrayStr[3]}")
    print(f"b = {b}")
    print(f"sum = {sum(intArr)}, average = {sum(intArr) / len(arrayStr)}")
else:
     print("Ошибка! Введите последовательно через запятую 6 чисел")
