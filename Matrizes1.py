import numpy as np

arr = np.array([[1, 2, 3],
               [4, 5, 6]])

#######################################

x = np.zeros((2,3))
print(x)
y = np.ones((3,2))
print (y)
z = np.eye(3)
print(z)

#######################################

import numpy as np

notas = np.array([
    [85, 92, 78],
    [70, 88, 91],
    [62, 75, 80]
])

media_alunos = np.mean(notas, axis=1)
print(f"Média por aluno: {media_alunos}")

media_avaliacoes = np.mean(notas, axis=0)
print(f"Média por avaliação: {media_avaliacoes}")

# o mesmo exemplo, mas sem a biblioteca numpy

notas = [
    [85, 92, 78],
    [70, 88, 91],
    [62, 75, 80]
]

medias_alunos = [sum(aluno)/len(aluno) for aluno in notas]
print(f"Média por aluno: {medias_alunos}")

medias_avaliacoes = [
    sum(notas [i][j] for i in range(len(notas)))/len(notas)
    for j in range(len(notas[0]))
]

print(f"Média por avaliação: {medias_avaliacoes}")

####################################################

import numpy as np

linhas = 2
colunas = 4
matriz = []

for i in range (linhas):
    linha = []
    for j in range (colunas):
        elemento = float(input(f"Digite o elemento para a posição ({i},{j}): "))
        linha.append(elemento)
    matriz.append(linha)

    matriz_np = np.array(matriz)
    print(matriz_np)

#################################################

import numpy as np

manha = np.array([
    [12, 23, 11],
    [0.3, 1, 3],
    [9, 0.4, 2]
])
print(f"\nManhã:")
print(manha)
tarde = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])
print(f"\nTarde:")
print(tarde)

soma = sum(manha, tarde)
print(f"\nSoma:")
print(soma)

##############################################

import numpy as np

estoque_inicial = np.array([
    [20, 30, 40],
    [50, 60, 70],
    [80, 90, 100]
])
print("\nEstoque inicial:")
print(estoque_inicial)


vendidos = np. array([
    [12, 23, 15],
    [45, 40, 68],
    [34, 80, 90]
])
print("\nProdutos vendidos:")
print(vendidos)

estoque_final = estoque_inicial - vendidos
print(f"\nEstoque final:")
print(estoque_final)

#################################################

import numpy as np

ingredientes = np.array([
    [5, 7, 9],
    [3, 5, 6]
])

pedidos = np.array([
    [24, 30],
    [22, 27],
    [44, 33]
])

mult = np.dot(ingredientes, pedidos)
print(f"\nMultiplicação de pedidos e ingredientes:")
print(mult)

#########################################################

import numpy as np

salarios = np.array([
    [1500, 2200, 3000],
    [3100, 3500, 3800],
    [4000, 5000, 10000]
])

k = 1.10

mult = np.dot(k, salarios)

print("\nSalários antes do aumento:")
print(salarios)

print("\nSalários após o aumento:")
print(mult)

##########################################################

import numpy as np

matriz = np.array([
    [43, 89, 10],
    [23, 67, 90],
    [87, 23, 45]
])
print(matriz)

matriz = np.zeros_like(matriz)
print(matriz)

########################################################

import numpy as np

matriz = np.array([
    [43, 89, 10, 24],
    [23, 67, 90, 99],
    [87, 23, 45, 56],
    [112, 231, 345, 288]
])

print(matriz)

matriz = np.ones_like(matriz)
print(matriz)

#########################################################

import numpy as np

matriz = np.array([
    [43, 89, 10, 24, 75],
    [23, 67, 90, 99, 26],
    [87, 23, 45, 56, 84],
    [112, 231, 345, 288, 34],
    [934, 234, 542, 235, 765]
])
print("\nAntes:")
print(matriz)

matriz[0][1] = 99999
matriz[2][4] = 1000000

print("\nDepois:")
print(matriz)