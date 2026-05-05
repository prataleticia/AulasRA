matriz = [
    [1, 2, 3],
    [4, 5, 6]
]

elemento = matriz[1][2]
print("Elemento: ", elemento)

matriz[0][1] = 9
print("Matriz modificada: ", matriz)

##########################################
#Adc e Sub
import numpy as np

A = np.array([[1,2,3],
              [4,5,6]])
B = np.array([[7,8,9],
             [10,11,12]])

C = A+B
print("Matriz resultante da adição: ")
print(C)

#########################################
#Mult de matrizes

import numpy as np

A = np.array([[1,2,],
              [3,4]])
B = np.array([[5,6],
              [7,8]])

C = np.dot(A,B)
print("Matriz resultante da multiplicação: ")
print(C)

########################################

import numpy as np

arr_float = np.array([1,2,3], dtype=float)

arr_tuple = np.array((4,5,6))

print(arr_float)
print(arr_tuple)

#########################################

x = np.random.rand(2,2)
print(x)
y = np.transpose([[1,2],[3,4]])
print(y)
A = np.array([[1,2], [2,4]])
B = np.array([[5,6],[7,8]])
np.dot(A, B)
print(np.dot)

#########################################

A = np.array([[1,2], [3,4]])
np.sum(A)
print(np.sum)

########################################

A = np.array([[1,2], [3,4]])
np.mean(A)
print(np.mean)

########################################

A = np.array([[1,2], [3,4]])
np.max(A)
print(np.max)

########################################

A = np.array([[1,2], [3,4]])
np.min(A)

#########################################

# Criando uma matriz

linhas = 2
colunas = 4

matriz = []

for i in range(linhas):
    linha = []
    for j in range(colunas):
        elemento = float(input(f"Digite o elemento para a posição ({i}, {j}): "))
        linha.append(elemento)
    matriz.append(linha)

matriz_np = np.array(matriz)

print(matriz_np)