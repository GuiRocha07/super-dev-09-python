def exercicio01():
    for i in range(0, 5):
        print(f"Bem vindos")

# Ex.2: Criar uma função exercicio02
# Apresentar os números de 15 até 30 utilizando for
# Exemplo de saída:
# 15
# 16
# 17
# ...
# 30

def exercicio02():
    for i in range(15, 31):
        print(f"Número: {i}")




#Função:
# exercicio03
#Objetivo:
#Solicitar um número inteiro para o usuário e apresentar a tabuada deste número de 1 até 10.
# Regras:
#Utilizar input
# Converter o valor digitado para int
# Utilizar for
# Não utilizar vetor/lista
#Exemplo:
# Digite um número: 5
# Saída esperada:
# 5 x 1 = 5
# 5 x 2 = 10
# 5 x 3 = 15
# ..
# 5 x 10 = 50

def exercicio03():
    numero: int = int(input("Digite um número: "))

    for i in range(1, 11):
        print(numero, "x", i, "=", numero * i)

#Função:
# exercicio04
# Objetivo:
# Solicitar 5 números inteiros para o usuário e apresentar a soma total.
# Regras:
# - Utilizar input
# - Converter cada valor digitado para int
# - Utilizar for
# - Não utilizar vetor/lista
# Exemplo:
# Digite o 1º número: 10
# Digite o 2º número: 5
# Digite o 3º número: 8
# Digite o 4º número: 2
# Digite o 5º número: 1
# Saída esperada:
# Soma total: 26

def exercicio_04_soma():

    numero1: float = float(input("Digite o Primeiro número: "))
    numero2: float = float(input("Digite o Segundo número: "))
    numero3: float = float(input("Digite o Terceiro número: "))
    numero4: float = float(input("Digite o Quarto número: "))
    numero5: float = float(input("Digite o Quinto número: "))

    soma: float = numero1 + numero2 + numero3 + numero4 + numero5

    print(f"Resultado da soma: {soma}")


#Ex.5 - Criando um vetor com dados fixos
#--------------------------------------------------

#Função:
#exercicio05

#Objetivo:
#Criar um vetor chamado nomes e adicionar 4 nomes fixos, escritos diretamente no código.

#Regras:
#- Criar um vetor vazio chamado nomes
#- Adicionar os nomes utilizando append
#- Não utilizar for
#- Apresentar o vetor completo no final

#Exemplo:
#nomes = []
#nomes.append("Ana")
#nomes.append("Carlos")
#nomes.append("Maria")
#nomes.append("João")

#Saída esperada:
#"Ana", "Carlos", "Maria", "João"]

def exercicio05():
    nomes = []

    nomes.append("Guilherme")
    nomes.append("Gabriela")
    nomes.append("Maria")
    nomes.append("Alice")

    print(f"Nomes cadastrados: {nomes}")




#Ex.6 - Criando um vetor com frutas
#--------------------------------------------------

#Função:
#exercicio06

#Objetivo:
#Solicitar 3 frutas para o usuário e armazenar cada uma dentro de um vetor chamado frutas.

#Regras:
#- Criar um vetor vazio chamado frutas
#- Utilizar input para solicitar as frutas
#- Adicionar cada fruta no vetor utilizando append
#- Não utilizar for
#- Apresentar o vetor completo no final

#Exemplo:
#Digite a primeira fruta: Banana
#Digite a segunda fruta: Maçã
#Digite a terceira fruta: Uva

#Saída esperada:
#["Banana", "Maçã", "Uva"]

def exercicio06():
    frutas = []

    fruta1: str = input("Digite a primeira fruta: ")
    frutas.append(fruta1)

    fruta2: str = input("Digite a segunda fruta: ")
    frutas.append(fruta2)

    fruta3: str = input("Digite a terceira fruta: ")
    frutas.append(fruta3)

    print(f"Frutas cadastradas: {frutas}")



#Função:
#exercicio07

#Objetivo:
#Solicitar 4 números inteiros para o usuário e armazenar cada número dentro de um vetor chamado numeros.

#Regras:
#- Criar um vetor vazio chamado numeros
#- Utilizar input para solicitar os números
#- Converter cada valor digitado para int
#- Adicionar cada número no vetor utilizando append
#- Não utilizar for
#- Apresentar o vetor completo no final

#Exemplo:
#Digite o primeiro número: 10
#Digite o segundo número: 5
#Digite o terceiro número: 8
#Digite o quarto número: 2

#Saída esperada:
#[10, 5, 8, 2]

def exercicio07():
    numeros = []

    numero1 = int(input("Digite o primeiro número: "))
    numeros.append(numero1)

    numero2 = int(input("Digite o segundo número: "))
    numeros.append(numero2)

    numero3 = int(input("Digite o terceiro número: "))
    numeros.append(numero3)

    numero4 = int(input("Digite o quarto número: "))
    numeros.append(numero4)

    print(f"Números: {numeros}")

#Ex.8 - Manipulando um vetor de notas
# --------------------------------------------------
# Função:
# exercicio08
# Objetivo:
# Criar um vetor chamado notas, solicitar 4 notas para o usuário e depois realizar operações com esse vetor.
# Regras:
# - Criar um vetor vazio chamado notas
# - Utilizar input para solicitar as notas
#- Converter cada nota digitada para float
#- Adicionar cada nota no vetor utilizando append
#- Não utilizar for

#Depois de preencher o vetor, o programa deverá:

#1. Apresentar o vetor completo
#2. Apresentar a primeira nota digitada
#3. Apresentar a última nota digitada
#4. Alterar a segunda nota para 10
#5. Remover a terceira nota do vetor
#6. Apresentar o tamanho final do vetor
#7. Calcular a média das notas que ficaram no vetor
#8. Apresentar o vetor final
#9. Apresentar a média final

#Exemplo:
#Digite a primeira nota: 8
#Digite a segunda nota: 6
#Digite a terceira nota: 7
#Digite a quarta nota: 9

#Saída esperada:
#Vetor original: [8.0, 6.0, 7.0, 9.0]
#Primeira nota: 8.0
#Última nota: 9.0
#Vetor final: [8.0, 10.0, 9.0]
#Tamanho final: 3
#Média final: 9.0

#==================================================
#EXERCÍCIOS DE PYTHON - FOR COM VETOR
#==================================================

#Arquivo:
#exercicios_for_vetores.py

#Orientações gerais:
#- Criar uma função para cada exercício.
#- Utilizar exatamente o nome da função indicado.
#- Utilizar vetor/lista.
#- Utilizar for.
#- Não utilizar while.
#- Testar uma função por vez, chamando a função no final do arquivo.

def exercicio08():
    notas = []

    nota1: float = float(input("Digite a primeira nota: "))
    notas.append(nota1)

    nota2: float = float(input("Digite a segunda nota: "))
    notas.append(nota2)

    nota3: float = float(input("Digite a terceira nota: "))
    notas.append(nota3)

    nota4: float = float(input("Digite a quarta nota: "))
    notas.append(nota4)

    # 1. Apresentar o vetor completo
    print(f"Vetor original: {notas}")

    # 2. Apresentar a primeira nota
    print(f"Primeira nota: {notas[0]}")

    # 3. Apresentar a última nota
    print(f"Última nota: {notas[3]}")

    # 4. Alterar a segunda nota para 10
    notas[1] = 10

    # 5. Remover a terceira nota do vetor
    notas.pop(2)

    # 6. Apresentar o tamanho final do vetor
    print(f"Tamanho final: {len(notas)}")

    # 7. Calcular a média das notas restantes
    media: float = (notas[0] + notas[1] + notas[2]) / len(notas)

    # 8. Apresentar o vetor final
    print(f"Vetor final: {notas}")

    # 9. Apresentar a média final
    print(f"Média final: {media}")


#Ex.9 - Percorrendo um vetor de nomes
#--------------------------------------------------

#Função:
#exercicio09

#Objetivo:
#Criar um vetor chamado nomes com 5 nomes fixos e apresentar cada nome utilizando for.

#Regras:
#- Criar o vetor com dados escritos diretamente no código
#- Utilizar for para percorrer o vetor
#- Apresentar um nome por linha

#Exemplo de vetor:
#nomes = ["Ana", "Carlos", "Maria", "João", "Pedro"]

#Saída esperada:
#Ana
#Carlos
#Maria
#João
#Pedro


def exercicio09():
    nomes = []

    nomes.append("Ana")
    nomes.append("Carlos")
    nomes.append("Maria")
    nomes.append("João")
    nomes.append("Pedro")

    for i in range(0, len(nomes)):
        print(f"{i + 1} Nome: {nomes[i]}")

def exercicio10():
    frutas = []

    # Cadastrar as frutas
    for i in range(0, 5):
        fruta: str = input(f"Digite a {i + 1}ª fruta: ")
        frutas.append(fruta)

    print("\nFrutas cadastradas:")

    # Apresentar as frutas
    for i in range(0, len(frutas)):
        print(f"Fruta {i + 1}: {frutas[i]}")

def exercicio11():
    numeros = []

    # Solicitar os números
    for i in range(0, 5):
        numero: int = int(input(f"Digite o {i + 1}º número: "))
        numeros.append(numero)

    soma: int = 0

    # Somar os valores do vetor
    for i in range(0, len(numeros)):
        soma += numeros[i]

    print(f"Números digitados: {numeros}")
    print(f"Soma total: {soma}")


def exercicio12():
    numeros = []

    for i in range(0, 6):
        numero: int = int(input(f"Digite o {i + 1} numero:"))
        numeros.append(numero)
        
    soma: int = 0
    for i in range(0, len (numeros)):
        soma += numeros[i]
        
    quantidade_pares = 0

    for i in range(0, 6):
        if numeros[i] % 2 == 0:
            quantidade_pares += 1
    print(f"Soma total: {soma}")
    print("Quantidade de pares:", {quantidade_pares})


def exercicio13():
    notas = []

    # Solicitar as notas
    for i in range(0, 4):
        nota: float = float(input(f"Digite a {i + 1}ª nota: "))
        notas.append(nota)

    soma: float = 0

    # Somar as notas
    for i in range(0, len(notas)):
        soma += notas[i]

    media: float = soma / len(notas)

    print(f"Notas digitadas: {notas}")
    print(f"Média final: {media}")

    if media >= 7:
        print("Situação: Aprovado")
    else:
        print("Situação: Reprovado")


exercicio01()











    











    

