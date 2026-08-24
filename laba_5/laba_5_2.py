import openpyxl as xl
book = xl.open("5.2.matrix.xlsx")
sheet = book.active
inf = float('Inf')
G = []

def getAllPath(G, start):
    n = len(G)
    Q = [(0, start)]
    d = [inf for i in range(n)]
    d[start] = 0
    while len(Q) != 0:
        (cost, u) = Q.pop(0)
        for v in range(n):
            if d[v] > d[u] + G[u][v]:
                d[v] = d[u] + G[u][v]
                Q.append((d[v], v))
    return d


def getPath(f):
    global d
    n = len(G)
    path = [f]
    while f != start:
        for v in range(n):
            if d[v] == d[f] - G[f][v]:
                path.append(v)
                f = v
    return path[::-1]

def FillArray():
    for i in range(2, 23):
        G.append([])
        for j in range(1, 22):
            if sheet[i][j].value == 'inf':
                sheet[i][j].value = inf
            G[i - 2].append(sheet[i][j].value)


start = int(input("Выберите начало (0 - 20): "))
end = int(input("Выберите конец (0 - 20): "))
FillArray()
d = getAllPath(G, start)
if d[end] == inf:
    print('Нет путей')
else:
    x = getPath(end)
    print('Кратчайший путь: ', end='')
    for i in range(len(x)):
        if i == len(x) - 1:
            print(x[i])
        else:
            print(x[i], '--> ', end='')
    print("Кратчайшее расстояние = ", d[end])