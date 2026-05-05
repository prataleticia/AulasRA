# exercicio 1

idade = int(input("Digite sua idade: "))
print("No Brasil, o voto é permitido para quem tem 16 anos ou mais")
if idade >= 16:
    print("Você já pode votar!")
else:
    print("Você ainda não tem idade para votar!")

#simples: apenas if e else
###########################

# exercicio 2

valor = int(input("Digite um valor inteiro: "))
if valor > 0:
    print("O número ", valor, "é positivo!")
elif valor < 0:
    print("O número ", valor, "é negativo!")
else:
    print("O número é zero!")

#Condicional: há elif

############################

# exercicio 3

valor_total = float(input("Digite o valor total da compra:"))
desconto = (10 / 100 * valor_total)
total = valor - desconto
if valor_total > 100:
    print("O valor total a ser pago é: ", total)
else:
    print("Nas compras acima de R$100,00, você ganha 10% de desconto!")

#simples: somente if e else

############################

# exercicio 4

nota = float(input("Digite sua nota: "))
if nota >= 90:
    print("Parabéns!! Você foi aprovado!")
elif nota >= 70 and nota <=89:
    print("Aprovado!")
elif nota >= 40 and nota <= 69:
    print("Em recuperação!")
else:
    print("Reprovado!")

#Condicional: há a presença de elif

############################

# exercicio 5

numero = int(input("Digite um numero inteiro: "))
resto = numero % 2
if numero % 2 == 0:
    print("O numero é par!")
else:
    print("O numero é ímpar!")

#Simples: somente if e else

#############################

# exercicio 6

numero1 = int(input("Digite um numero inteiro:"))
numero2 = int(input("Digite outro numero inteiro:"))
if numero1 > numero2:
    print("O número ", numero1, "é maior!")
elif numero1 < numero2:
    print("O número ", numero2, "é maior!")
elif numero1 == numero2:
    print("Os números são iguais!")

#Condicional: há a presença de elif

#############################

# exercicio 7

usuario_correto = "leleca"
nome = input("Digite seu nome: ")
if usuario_correto == nome:
    print("Acesso concedido!")
else:
    print("Usuário desconhecido!")

#Simples: somente if e else

##############################

# exercicio 8

peso = float(input("Digite o seu peso: "))
altura = float(input("Digite sua altura em centímetros: "))
IMC = peso / (altura * altura)
if IMC > 25:
    print("Acima do peso ideal!")
else:
    print("Peso dentro da normalidade!")

#Simples: somente if e else

##################################

# exercicio 9

lado1 = int(input("Digite o valor do primeiro lado"))
lado2 = int(input("Digite o valor do segundo lado"))
lado3 = int(input("Digite o valor do terceiro lado"))
if lado1 == lado2 == lado3:
    print("Triângulo equilátero")
elif lado1 == lado2 or lado2 == lado3 or lado3 == lado1:
    print("Triangulo Isóceles")
else:
    print("Triangulo escaleno")

    #Condicional: Pois tem o elif

##################################

# exercicio 10

numero = int(input("Digite um numero inteiro: "))
if numero % 5 == 0:
    print("O numero ", numero, "é um multiplo de 5")
else:
    print("Não é um multiplo de 5")

    #simples: pois tem somente if e else

##################################

# exercicio 11

idade = int(input("Digite sua idade: "))
if idade >= 5 and idade <= 7:
    print("Sua classificação é INFANTIL A")
elif idade >= 8 and idade <= 10:
    print("Sua classificação é INFANTIL B")
elif idade >= 11 and idade <= 13:
    print("Sua classificação é JUVENIL A")
elif idade >= 14 and idade <= 17:
    print("Sua classificação é JUVENIL B")
else:
    print("Adulto.")

    #Condicional: Tem a presença de elif

###################################

# exercicio 12

distancia = float(input("Digite a distância em km: "))
v1 = distancia * 0.45
v2 = distancia * 0.50
if distancia <= 200:
    print("O valor da passagem será ", v2)
else:
    print("O valor da passagem será ", v1)

    #simples: somente if e

####################################

# exercicio 13

ano = int(input("Digite um ano: "))
if ano % 2 == 0:
    print("O ano é bissexto!")
else:
    print("O ano não é bissexto!")

#Simples: somente if e else

####################################

# exercicio 14

salario = float(input("Digite o valor do seu salário: "))

s1 = salario * (15 / 100)
s2 = salario * (10 / 100)

if salario <= 1621:
    print("Seu aumento será de: ", s1)
else:
    print("Seu aumento será de: ", s2)

#Simples: somente if e else

###################################

# exercicio 15

velocidade = float(input("Digite o valor da velocidade: "))
if velocidade > 80:
    print("Você foi multado!")
else:
    print("Você está dentro do limite de velocidade!")

acima = (velocidade - 80) * 7

if velocidade > 80:
    print("O valor da sua multa será de: ", acima)
else:
    print("Não há valor de multa a ser informado!")

#Condicional: há a presença de elif

#################################

# exercicio 16

temp = int(input("Digite o valor da temperatura em celcius: "))
kf = input("Quer converter para Fahrenheit ou Kelvin? Digite F ou K: ")

f = temp * 9 / 5 + 32
k = temp + 273.15

if kf == "F":
    print("Resultado da conversão: ", f)
else:
    print("Resultado da conversão: ", k)

#Simples: somente if e else

#################################

# exercicio 17

metros = float(input("Digite o tamanho em metros quadrados: "))
if metros > 54:
    print("Você precisará comprar mais de uma lata de tinta!")
else:
    print("Uma lata de tinta será o suficiente!")

#Simples: somente if e else

#################################

# exercicio 18

valor_casa = float(input("Digite o valor da casa: "))
salario = float(input("Digite o valor do seu salário: "))
anos = float(input("Em quantos anos irá pagar? "))

valor_max = salario * 0.30
valor_prestacao = valor_max + salario

if valor_max < salario:
    print("Seu emprestimo foi aprovado!")
else:
    print("Seu emprestimo foi reprovado!")

#Simples: somente if e else



