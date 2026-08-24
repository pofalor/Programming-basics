number = input("Введите трехзначное число: ")
checkNumber = int(number)
if(checkNumber // 1000 < 1 and checkNumber // 100 >= 1):
    result = number[::-1]
    print("Число {t} при прочтении справа налево: {r}".format(t = number, r = result))
else:
    print("Ошибка, введено не трёхзначное число")
