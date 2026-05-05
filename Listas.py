# gere um programa que registre o nome de uma turma de 3 alunos.

aluno1 = input("Digite o nome do aluno 1: ") # Linha corrigida!
aluno2 = input("Digite o nome do aluno 2: ")
aluno3 = input("Digite o nome do aluno 3: ")


print(f"Os alunos da turma são: \n {aluno1} \n {aluno2} \n {aluno3}")

######################################################

# agora em forma de lista

nomes_alunos = []

for i in range (3):
    nome = input(f"Digite o nome do aluno {i + 1}: ")
    nomes_alunos.append(nome)

# terceiro passo, crie mais um loop para apresentar os nomes registrados
print("\nNomes dos alunos registrados: ")
for nome in nomes_alunos:
    print(nome)


print(f"\nO segundo nome da lista é: {nomes_alunos[1]}")

###############################################################

# Construam um programa que registre o nome dos alunos de uma
# turma. A turma pode variar a quantidade de alunos. O programa
# deve ler a quantidade de alunos da turma e ler o nome de cada
# aluno e registrar e apresentar os nomes da lista na tela

quantidade = int(input("Digite a quantidade de alunos da turma: "))
nomes_alunos = []

for i in range (0, quantidade):
    nome = input(f"Digite o nome do aluno {i + 1}: ")
    nomes_alunos.append(nome)

print(f"A quantidade de alunos registrados foi: {quantidade}")
print(f"\nOs nomes registrados são: ")

for nomes in nomes_alunos:
    print(nomes)

##################################################################

sualista = [1,2,3,4,5]
sualista [3] = 500
i = 0
while i<5:
    print(sualista[i])
    i = i+1

###############################

umalista = []
umalista.append("joaozinho")
umalista.append("chico")
umalista.remove('joaozinho')
i = 0
while i<1:
    print(umalista[i])
    i = i+1

################################

lista = [1,2,3,4,5,6,7,8,9]

elemento_removido = lista.pop(2)
print(elemento_removido)

i = 0
while i<8:
    print(lista[i])
    i = i+1

#################################

listaa = [1,2,3,4,5]

tamanho = len(listaa)
print(f"O tamanho da lista é: {tamanho}")
