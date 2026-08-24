weightX = int(input("X кг шоколадных конфет: "))
priceX = int(input("Стоимость {x} кг конфет: ".format(x = weightX)))
weightY = int(input("Y кг ирисок: "))
priceY = int(input("Стоимость {y} кг ирисок: ".format(y = weightY)))

priceXKg = priceX / weightX
priceYKg = priceY / weightY
r = priceXKg / priceYKg
print("\nСтоимость 1 кг шоколадных конфет: {kgx}\n\
Стоимость 1 кг ирисок: {kgy}\n\
Шоколадные конфеты в {r} раз дороже ирисок".format(kgx = priceXKg, kgy = priceYKg, r = r))
