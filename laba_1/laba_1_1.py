from math import sqrt

cathet1 = int(input("Введите катет 1: "))
cathet2 = int(input("Введите катет 2: "))

hypotenuse = sqrt(cathet1**2 + cathet2**2)
P = cathet1 + cathet2 + hypotenuse

print("Гипотенуза: c = {c} \nПериметр: P = {P}".format(c = hypotenuse, P = P))
