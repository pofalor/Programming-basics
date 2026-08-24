number = input("Введите трехзначное число: ")
checkNumber = int(number)
if(checkNumber // 1000 < 1 and checkNumber // 100 >= 1):
    result = number[1:]+number[0]
    print("Полученное число: {r}".format(r = result))
else:
    print("Ошибка, введено не трёхзначное число")