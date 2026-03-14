matriz = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

print(matriz[-1][-1])#output: 9

def show(matrix):
    for row in matrix:
        for element in row:
            print(element)
show(matriz)
#igual se poueden usar los mismos métodos de append y extend pero una lista bidimensional