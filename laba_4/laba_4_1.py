# matrix from screen
import numpy as np
def readGraph():
    m = int(input("Введите количество рёбер:"))
    n = int(input("Введите количество вершин:"))
    listValues = np.array([[0] * m for i in range(n)])
    for i in range(m):
        a, b = input().split()
        a = int(a)
        b = int(b)
        if a == b:
            listValues[a][i] = 2
        else:
            listValues[a][i] = 1
            listValues[b][i] = 1
    return listValues

def PrintGraph(gr):
    str = '\r\n'
    for i in gr:
        for a in i:
            str += f"{a} "
        str += "\r\n"
    print(str)

#a)
def WriteIncidentEdges(gr):
    b = 0
    print(f"a)")
    for edge in gr:
        indexes = np.where(edge != 0)[0]
        print(f"Инцидентные ребра для вершины {b}: {indexes}")
        b+=1
#б)
def WritePeakPower(gr):
    b = 0
    print(f"б)")
    for edge in gr:
        power = np.count_nonzero(edge != 0)
        print(f"Степерь вершины {b}: {power}")
        b+=1

#в)
def CheckZeroPower(gr):
    b = 0
    print(f"в)")
    isExpected = False
    for edge in gr:
        edgesNonZero = np.count_nonzero(edge != 0)
        if edgesNonZero == 0:
            print(f"Вершина со степенью 0: {b}")
            isExpected = True
        b += 1
    if isExpected == False:
        print(f"Отсутствуют вершины с со степенью 0")

#г)
def CountIncidentEdges(gr):
    countIncident = 0
    print(f"г)")
    for edge in gr:
        edgesNonZero = np.count_nonzero(edge != 0)
        if edgesNonZero == 1:
            countIncident += 1
    print(f"Число вершин, инцидентных только одному ребру: {countIncident}")

#д)
def MaxIncidentEdges(gr):
    countIncident = 0
    print(f"д)")
    for edge in gr:
        edgesNonZero = np.count_nonzero(edge != 0)
        if edgesNonZero > countIncident:
            countIncident = edgesNonZero
    print(f"наибольшее число смежных между собой ребер, инцидентных одной и той же вершине: {countIncident}")

#е)
def CheckLoops(gr):
    b = 0
    print(f"е)")
    isExpected = False
    for edge in gr:
        edgesWithLoop = np.count_nonzero(edge == 2)
        if edgesWithLoop > 0:
            print(f"Петля у вершины: {b}")
            isExpected = True
        b += 1
    if isExpected == False:
        print(f"Петли отсутствуют")

graph = readGraph()
PrintGraph(graph)
WriteIncidentEdges(graph)
WritePeakPower(graph)
CheckZeroPower(graph)
CountIncidentEdges(graph)
MaxIncidentEdges(graph)
CheckLoops(graph)
