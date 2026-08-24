a = int(input("Введите первое число:"))
b = int(input("Введите второе число:"))

#рекурсия
def NOD(m, n):
    res = m
    if m != n:
        if m > n:
            m = m - n
            res = NOD(m,n)
        else:
            n = n - m
            res = NOD(m,n)
    return res

result = NOD(a,b)
print(f"НОД: {result}")

#цикл
while a != b:
    if a > b:
        a = a - b
    else:
        b = b - a

print(f"НОД: {a}")