s = input("Введите любую фразу(от 10 символов): ")
if(len(s) > 10):
    print("a = ", s[:4])
    print("b = ", s[-4:])
    x = len(s) / 2
    x1 = int(x)
    if x - x1 == 0:
        print("c = ", s[x1-1]+s[x1])
    else:
        print("c = ", s[x1])
    print("d = ", s[2:8])
else:
     print("Введите строку длиной больше 10 символов")
