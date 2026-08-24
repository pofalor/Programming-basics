import random
import threading
import time


def PrintArray(d):
    while True:
        print(d)
        time.sleep(1)


def SortArray(d):
    while True:
        tx = open("output.txt", "w")
        d.sort(key=str.lower)
        tx.write(str(d))
        tx.close()
        time.sleep(5)


resultArray = []
thread1 = threading.Thread(target=PrintArray, args=(resultArray,))
thread2 = threading.Thread(target=SortArray, args=(resultArray,))
thread1.start()
thread2.start()
s = str()
while True:
    wordLength = random.randint(1, 9)
    for i in range(wordLength):
        s1 = chr(random.randint(32, 126))
        s += s1
    resultArray.append(s)
    s = str()
    time.sleep(1)
