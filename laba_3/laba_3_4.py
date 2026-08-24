length = int(input("Введите n: "))
#a)
def findNumbersMultipleValue(num, value):
    maxMultiple = int(num / 7)
    result = []
    for i in range(1, maxMultiple + 1):
        result.append(i * value)
    print(f"a): {result}")
#b)
def findRowEasyNumbers(len):
    newList = [i for i in range(2, len + 1)]
    result = [i for i in range(1, len + 1)]
    for i in newList:
        for a in newList:
            if a * i in result:
                result.remove(i * a)
    print(f"б): {result}")

findNumbersMultipleValue(length, 7)
findRowEasyNumbers(length)

