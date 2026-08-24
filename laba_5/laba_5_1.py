numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
letters = list(map(chr, range(97, 123)))
countLetters = 0
countNumbers = 0
with open('in.txt', 'r') as f:
    with open('out.txt', 'w') as new_f:
        allTxt = f.read()
        for symbol in allTxt:
            if any(t == symbol for t in numbers):
                countNumbers += 1
            elif(t.lower() == symbol.lower() for t in letters):
                countLetters += 1
        res = f"Цифр:{countNumbers}\nБукв:{countLetters}\nБольше "
        if countLetters > countNumbers:
            res += "латинских букв"
        else:
            res += "цифр"
        new_f.write(res)
        print('\n Результат записан в новый файл!')