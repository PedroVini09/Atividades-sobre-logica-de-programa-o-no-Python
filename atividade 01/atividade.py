# #atividade 01

# # numero_inteiro = 10
# # numero_float = 3.14
# # texto = "Olá mundo"
# # valor_booleano = True

# # print(type(numero_inteiro))
# # print(type(numero_float))
# # print(type(texto))
# # print(type(valor_booleano))

# #atividade 02
# # idade = 25
# # print("Eu tenho " + str(idade) + " anos.")

# #atividade 03
# # numero1 = int(input("Digite o primeiro número: "))
# # numero2 = int(input("Digite o segundo número: "))

# # soma = numero1 + numero2

# # print("A soma é:", soma)

# #atividade 04
# # numero = 15.89
# # numero_inteiro = int(numero)

# # print(numero_inteiro)

# #atividade 05
# # x = 10
# # y = 5

# # resultado = x > y

# # print(resultado)
# # print(type(resultado))

# #atividade 06
# # nome = input("Digite seu nome: ")
# # idade = input("Digite sua idade: ")
# # altura = input("Digite sua altura: ")

# # print(f"Olá {nome}, você tem {idade} anos e mede {altura} metros.")

# #atividade 07

# # numero_texto = "50"

# # # 1 Converter para inteiro
# # resultado1 = int(numero_texto) * 2

# # # 2 Converter para float
# # resultado2 = float(numero_texto) * 2

# # # 3 Manter como string
# # resultado3 = numero_texto * 2

# # print(resultado1)
# # print(resultado2)
# # print(resultado3)

# #atividade 08

# numero = int(input("Digite um número inteiro: "))

# antecessor = numero - 1
# sucessor = numero + 1

# print(f"O antecessor é {antecessor} e o sucessor é {sucessor}")

# #atividade 09

# nota1 = float(input("Digite a primeira nota: "))
# nota2 = float(input("Digite a segunda nota: "))

# media = (nota1 + nota2) / 2

# print(f"A média do aluno é {media:.1f}")

# #atividade 10

# numero = float(input("Digite um número: "))

# dobro = numero * 2
# triplo = numero * 3
# raiz = numero ** 0.5

# print(f"O dobro é {dobro}")
# print(f"O triplo é {triplo}")
# print(f"A raiz quadrada é {raiz:.2f}")

# #atividade 11
# balas = 50
# criancas = 6

# cada_um = balas // criancas
# sobra = balas % criancas

# print(f"Cada criança recebe {cada_um} balas")
# print(f"Sobram {sobra} balas")

# #atividade 12

# dolar = 5.80

# reais = float(input("Quanto dinheiro você tem na carteira (R$)? "))

# valor_dolar = reais / dolar

# print(f"Você pode comprar {valor_dolar:.2f} dólares")

# #atividade 13
# idade = int(input("Digite sua idade: "))
# convite = input("Você possui convite? (True/False): ")

# convite = convite == "True"

# acesso = idade > 18 and convite

# print(acesso)

# #atividade 14
# preco = float(input("Digite o preço do produto: R$ "))

# novo_preco = preco - (preco * 15 / 100)

# print(f"O preço com desconto é R$ {novo_preco:.2f}")

# #atividade 15

# velocidade = float(input("Digite a velocidade do carro (km/h): "))

# if velocidade > 80:
#     print("Você foi multado por excesso de velocidade!")
# else:
#     print("Boa viagem!")

# #atividade 16
# numero = int(input("Digite um número inteiro: "))

# if numero % 2 == 0:
#     print("O número é PAR")
# else:
#     print("O número é ÍMPAR")
    
# #atividade 17
# n1 = float(input("Digite o primeiro número: "))
# n2 = float(input("Digite o segundo número: "))

# if n1 > n2:
#     print("O primeiro valor é maior.")
# elif n2 > n1:
#     print("O segundo valor é maior.")
# else:
#     print("Não existe valor maior, os dois são iguais.")
    
# #atividade 18
# distancia = float(input("Digite a distância da viagem (km): "))

# if distancia <= 200:
#     preco = distancia * 0.50
# else:
#     preco = distancia * 0.45

# print(f"O preço da viagem é €{preco:.2f}")

# #atividade 19

# ano_nascimento = int(input("Digite seu ano de nascimento: "))
# ano_atual = 2025

# idade = ano_atual - ano_nascimento

# if idade <= 12:
#     print("Criança")
# elif idade <= 17:
#     print("Adolescente")
# elif idade <= 64:
#     print("Adulto")
# else:
#     print("Sénior")
    
# #atividade 20
# valor_casa = float(input("Valor da casa: "))
# salario = float(input("Salário do comprador: "))
# anos = int(input("Em quantos anos vai pagar: "))

# meses = anos * 12
# prestacao = valor_casa / meses
# limite = salario * 0.30

# print(f"Prestação mensal: R${prestacao:.2f}")

# if prestacao > limite:
#     print("Empréstimo NEGADO")
# else:
#     print("Empréstimo APROVADO")
    
# #atividade 21
# n1 = float(input("Digite o primeiro número: "))
# n2 = float(input("Digite o segundo número: "))
# operacao = input("Digite a operação (+, -, *, /): ")

# if operacao == "+":
#     print("Resultado:", n1 + n2)
# elif operacao == "-":
#     print("Resultado:", n1 - n2)
# elif operacao == "*":
#     print("Resultado:", n1 * n2)
# elif operacao == "/":
#     if n2 != 0:
#         print("Resultado:", n1 / n2)
#     else:
#         print("Erro: divisão por zero")
# else:
#     print("Operação inválida")
    
# #atividade 22
# for numero in range(1, 51):
#     if numero % 2 == 0:
#         print(numero)
        
# #atividade 23
# soma = 0

# for i in range(6):
#     numero = int(input("Digite um número: "))

#     if numero % 2 == 0:
#         soma += numero

# print("A soma dos números pares é:", soma)

# #atividade 24
# from random import randint

# numero_secreto = randint(0, 10)
# tentativas = 0
# acertou = False

# while not acertou:
#     chute = int(input("Tente adivinhar o número (0 a 10): "))
#     tentativas += 1

#     if chute < numero_secreto:
#         print("Mais alto...")
#     elif chute > numero_secreto:
#         print("Mais baixo...")
#     else:
#         acertou = True

# print(f"Parabéns! Você acertou em {tentativas} tentativas.")

# #atividade 25

# soma = 0
# contador = 0

# while True:
#     numero = int(input("Digite um número (999 para parar): "))

#     if numero == 999:
#         break

#     soma += numero
#     contador += 1

# print("Quantidade de números digitados:", contador)
# print("Soma total:", soma)

# #atividade 26

# while True:
#     numero = int(input("Digite um número para ver a tabuada (negativo para sair): "))

#     if numero < 0:
#         break

#     for i in range(1, 11):
#         print(f"{numero} x {i} = {numero * i}")

#     print("-" * 20)


# #atividade 27
# frase = input("Digite uma frase: ").upper().replace(" ", "")

# invertida = frase[::-1]

# if frase == invertida:
#     print("É um palíndromo!")
# else:
#     print("Não é um palíndromo.")
    
# #atividade 28

# mais18 = 0
# homens = 0
# mulheres_menos20 = 0

# while True:
#     idade = int(input("Digite a idade: "))
#     sexo = input("Sexo (M/F): ").upper()

#     if idade > 18:
#         mais18 += 1

#     if sexo == "M":
#         homens += 1

#     if sexo == "F" and idade < 20:
#         mulheres_menos20 += 1

#     continuar = input("Quer continuar? (S/N): ").upper()

#     if continuar == "N":
#         break

# print("Pessoas com mais de 18 anos:", mais18)
# print("Homens cadastrados:", homens)
# print("Mulheres com menos de 20 anos:", mulheres_menos20)

# #atividade 29
# valores = []

# for i in range(5):
#     numero = int(input("Digite um número: "))
#     valores.append(numero)

# print("Lista completa:", valores)
# print("Maior valor:", max(valores))
# print("Menor valor:", min(valores))

# #atividade 30

# numeros = []

# while True:
#     n = int(input("Digite um número: "))
#     numeros.append(n)

#     continuar = input("Quer continuar? [S/N]: ").upper()
#     if continuar == "N":
#         break

# pares = []
# impares = []

# for num in numeros:
#     if num % 2 == 0:
#         pares.append(num)
#     else:
#         impares.append(num)

# print("Lista completa:", numeros)
# print("Pares:", pares)
# print("Ímpares:", impares)

# #atividade 31

# def area(largura, comprimento):
#     resultado = largura * comprimento
#     print(f"A área é {resultado}m²")


# area(10, 20)

# #atividade 32

# def fatorial(n):
#     resultado = 1

#     for i in range(1, n + 1):
#         resultado *= i

#     return resultado


# numero = int(input("Digite um número: "))
# print("Fatorial:", fatorial(numero))

# #atividade 33

# from datetime import date

# def voto(ano_nascimento):
#     idade = date.today().year - ano_nascimento

#     if idade < 16:
#         return "NEGADO"
#     elif idade == 16 or idade == 17 or idade > 70:
#         return "OPCIONAL"
#     else:
#         return "OBRIGATÓRIO"


# ano = int(input("Digite o ano de nascimento: "))
# print("Situação do voto:", voto(ano))

# #atividade 34

# matriz = []
# soma_pares = 0

# for i in range(3):
#     linha = []

#     for j in range(3):
#         valor = int(input(f"Digite um valor para [{i},{j}]: "))
#         linha.append(valor)

#         if valor % 2 == 0:
#             soma_pares += valor

#     matriz.append(linha)

# print("Matriz:")

# for linha in matriz:
#     print(linha)

# print("Soma dos valores pares:", soma_pares)

# #atividade 35

# def notas(*n):
#     dados = {}

#     dados["quantidade"] = len(n)
#     dados["maior"] = max(n)
#     dados["menor"] = min(n)
#     dados["media"] = sum(n) / len(n)

#     if dados["media"] >= 7:
#         dados["situacao"] = "Aprovado"
#     else:
#         dados["situacao"] = "Reprovado"

#     return dados


# resultado = notas(7, 8, 6, 9, 5)

# print(resultado)

# #atividade 36
# aluno = {}

# aluno["nome"] = input("Nome do aluno: ")
# aluno["media"] = float(input("Média do aluno: "))

# if aluno["media"] >= 7:
#     aluno["situacao"] = "Aprovado"
# elif aluno["media"] >= 5:
#     aluno["situacao"] = "Recuperação"
# else:
#     aluno["situacao"] = "Reprovado"

# print(aluno)

# #atividade 37

# from random import randint

# jogo = {
#     "Jogador1": randint(1,6),
#     "Jogador2": randint(1,6),
#     "Jogador3": randint(1,6),
#     "Jogador4": randint(1,6)
# }

# print("Valores sorteados:")
# for jogador, valor in jogo.items():
#     print(jogador, "tirou", valor)

# ranking = sorted(jogo.items(), key=lambda x: x[1], reverse=True)

# print("\nRanking:")
# for posicao, jogador in enumerate(ranking, start=1):
#     print(posicao, "-", jogador[0], "com", jogador[1])
    
# #atividade 38

# from datetime import date

# pessoa = {}

# pessoa["nome"] = input("Nome: ")
# ano = int(input("Ano de nascimento: "))
# pessoa["idade"] = date.today().year - ano

# ctps = int(input("Carteira de trabalho (0 se não tem): "))
# pessoa["ctps"] = ctps

# if ctps != 0:
#     pessoa["ano_contratacao"] = int(input("Ano de contratação: "))
#     pessoa["salario"] = float(input("Salário: "))
#     pessoa["aposentadoria"] = pessoa["idade"] + ((pessoa["ano_contratacao"] + 35) - date.today().year)

# print(pessoa)

# #atividade 39

# jogador = {}
# gols = []

# jogador["nome"] = input("Nome do jogador: ")
# partidas = int(input("Quantas partidas jogou: "))

# for i in range(partidas):
#     gol = int(input(f"Gols na partida {i+1}: "))
#     gols.append(gol)

# jogador["gols"] = gols
# jogador["total"] = sum(gols)

# print(jogador)

# #atividade 40

# pessoas = []
# soma_idade = 0
# mulheres = []

# while True:
#     pessoa = {}

#     pessoa["nome"] = input("Nome: ")
#     pessoa["sexo"] = input("Sexo (M/F): ").upper()
#     pessoa["idade"] = int(input("Idade: "))

#     soma_idade += pessoa["idade"]

#     if pessoa["sexo"] == "F":
#         mulheres.append(pessoa["nome"])

#     pessoas.append(pessoa)

#     continuar = input("Quer continuar? (S/N): ").upper()
#     if continuar == "N":
#         break

# media = soma_idade / len(pessoas)

# print("Total de pessoas:", len(pessoas))
# print("Média de idade:", media)
# print("Mulheres:", mulheres)

# print("Pessoas acima da média:")
# for p in pessoas:
#     if p["idade"] > media:
#         print(p)
        
# #atividade 41

# time = []

# while True:
#     jogador = {}
#     gols = []

#     jogador["nome"] = input("Nome do jogador: ")
#     partidas = int(input("Quantas partidas jogou: "))

#     for i in range(partidas):
#         gols.append(int(input(f"Gols na partida {i+1}: ")))

#     jogador["gols"] = gols
#     jogador["total"] = sum(gols)

#     time.append(jogador)

#     continuar = input("Quer continuar? (S/N): ").upper()
#     if continuar == "N":
#         break

# print("\nLista de jogadores:")
# for i, jogador in enumerate(time):
#     print(i, jogador["nome"])

# while True:
#     busca = int(input("Mostrar dados de qual jogador? (999 para parar): "))

#     if busca == 999:
#         break

#     if busca < len(time):
#         jogador = time[busca]

#         print(f"\nLevantamento do jogador {jogador['nome']}")
#         for i, g in enumerate(jogador["gols"]):
#             print(f"No jogo {i+1} fez {g} gols")
            
# #atividade 42

# import time

# def contagem(n):
#     if n == 0:  # Caso base
#         print("FOGO!")
#     else:
#         print(n)
#         time.sleep(1)  # opcional
#         contagem(n - 1)  # chamada recursiva


# contagem(5)

# #atividade 43

# def fatorial(n):
#     if n == 0 or n == 1:  # caso base
#         return 1
#     else:
#         return n * fatorial(n - 1)


# numero = int(input("Digite um número: "))
# print("Fatorial:", fatorial(numero))

# #atividade 44

# def fib(n):
#     if n == 1 or n == 2:  # caso base
#         return 1
#     else:
#         return fib(n - 1) + fib(n - 2)


# n = int(input("Digite o termo desejado: "))
# print("Valor:", fib(n))

# #atividade 45

# def somar_lista(lista):
#     if lista == []:  # caso base
#         return 0
#     else:
#         return lista[0] + somar_lista(lista[1:])


# numeros = [1, 2, 3, 4, 5]
# print("Soma:", somar_lista(numeros))

# #atividade 46

# def potencia(base, expoente):
#     if expoente == 0:  # caso base
#         return 1
#     else:
#         return base * potencia(base, expoente - 1)


# print(potencia(2, 3))

# #atividade 47

# def inverter(texto):
#     if texto == "":
#         return ""
#     else:
#         return texto[-1] + inverter(texto[:-1])


# palavra = input("Digite uma palavra: ")
# print("Invertida:", inverter(palavra))

# #atividade 48

def hanoi(n, origem, destino, auxiliar):
    if n == 1:
        print(f"Mover disco 1 de {origem} para {destino}")
    else:
        hanoi(n - 1, origem, auxiliar, destino)
        print(f"Mover disco {n} de {origem} para {destino}")
        hanoi(n - 1, auxiliar, destino, origem)


hanoi(3, "A", "C", "B")