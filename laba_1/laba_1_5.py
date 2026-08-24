number=int(input("Введите трехзначное число: "))
if(number // 1000 < 1 and number // 100 >= 1):
    #сначала первая цифра, потом вторая и третья
    sumNumbers = number // 100 + (number % 100) // 10 + number % 10
    mulNumbers = (number // 100) * ((number % 100) // 10) * (number % 10) 
    print("\nСумма цифр числа {t}: {s}\n\
Произведение цифр числа {t}: {m}".format(t = number, s = sumNumbers, m = mulNumbers))
else:
    print("Ошибка, введено не трёхзначное число")
