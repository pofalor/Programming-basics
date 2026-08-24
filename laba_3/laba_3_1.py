inp = input("Введите строку, оканчивающуюся точкой: ")
if(inp[-1] == "."):
    symbol = input("Введите символ, который необходимо удалить: ")

    words = inp.split()

    shortestWord = len(words[0])
    longestWord = 0

    for i in words:
        if(len(i) > longestWord):
            longestWord = len(i)
        if(len(i) < shortestWord):
           shortestWord = len(i)
       
    result = ""
       
    for i in inp:
        if(i != symbol):
            result += i*2

    print(f"Длина строки: {len(inp)}")
    print(f"Количество слов: {len(words)}")
    print(f"Длина самого короткого слова: {shortestWord}")       
    print(f"Длина самого длинного слова: {longestWord}")
    print(f"Преобразованная строка: {result}")       
else:
    print(f"Введите строку с точкой в конце")
