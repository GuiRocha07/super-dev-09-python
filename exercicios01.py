
def exercicio_01_mensagens():
    print("Bem-vindo ao Python!")
    print("Estou aprendendo a programar.")
    print("Python pode ser usado para criar vários tipos de programas.")


def exercicio_02_variaveis():
    nome: str = "Guilherme"
    idade: int = 27
    cidade: str = "Blumenau"

    print("Nome:", nome)
    print("Idade:", idade)
    print("Cidade:", cidade)


def exercicio_03_input_nome():
    nome: str = input("Digite seu nome: ").strip().title()

    print("Olá,", nome + "! Seja bem-vindo ao sistema.")


def exercicio_04_dados_pessoais():
    nome: str = input("Digite seu nome: ").strip().title()
    bairro: str = input("Digite seu bairro: ").strip().title()
    cidade: str = input("Digite sua cidade: ").strip().title()

    print(nome + " mora no bairro " + bairro + ", na cidade de " + cidade + ".")


def exercicio_05_idade_int():
    idade: int = int(input("Digite sua idade: "))

    print("Você tem", idade, "anos.")





def exercicio_06_soma():

    numero1: float = float(input("Digite o primeiro número: "))
    numero2: float = float(input("Digite o segundo número: "))

    soma: float = numero1 + numero2

    print("Resultado da soma:", soma)



def exercicio_08_maioridade():
    idade: int = int(input("Digite sua idade: "))

    if idade >= 18:
        print("Você é maior de idade.")
    else:
        print("Você é menor de idade.")




def exercicio_09_numero_positivo():
    numero: int = int(input("Digite um número: "))

    if numero > 0:
        print("O número é positivo.")
    else:
        print("O número não é positivo.")


def exercicio_10_entrada_evento():
    nome: str = input("Digite seu nome: ")
    idade: int = int(input("Digite sua idade: "))

    if idade >= 16:
        print(f"{nome}, você pode entrar no evento.")
    else:
        print(f"{nome}, você não pode entrar no evento.")


def exercicio_11_verificar_nota():
    nota: float = float(input("Digite a nota do aluno: "))

    if nota >= 7:
        print("Aluno aprovado.")
    else:
        print("Aluno reprovado.")


def exercicio_12_verificar_saldo():
    saldo: float = float(input("Digite seu saldo: "))
    valor_compra: float = float(input("Digite o valor da compra: "))

    if saldo >= valor_compra:
        print("Compra aprovada.")
    else:
        print("Saldo insuficiente.")


def exercicio_13_aprovacao_nota_frequencia():
    nota: float = float(input("Digite a nota: "))
    frequencia: int = int(input("Digite a frequência: "))

    if nota >= 7 and frequencia >= 75:
        print("Aluno aprovado.")
    else:
        print("Aluno reprovado.")


def exercicio_14_entrada_gratuita():
    idade: int = int(input("Digite sua idade: "))

    if idade < 6 or idade >= 60:
        print("Entrada gratuita.")
    else:
        print("Entrada paga.")


def exercicio_15_login_simples():
    usuario: str = input("Digite o usuário: ")
    senha: str = input("Digite a senha: ")

    if usuario == "admin" and senha == "1234":
        print("Login realizado com sucesso.")
    else:
        print("Usuário ou senha incorretos.")

def exercicio_16_mensagem_varias_vezes():
    contador: int = 1

    while contador <= 5:
        print("Estou aprendendo Python")
        contador += 1


def exercicio_17_numeros_pares():
    numero: int = 2

    while numero <= 20:
        print(numero)
        numero += 2


def exercicio_18_repetir_mensagem():
    mensagem: str = input("Digite uma mensagem: ")
    quantidade: int = int(input("Digite a quantidade de vezes: "))

    contador: int = 1

    while contador <= quantidade:
        print(mensagem)
        contador += 1


def exercicio_19_somar_1_ate_n():
    numero: int = int(input("Digite um número: "))

    contador: int = 1
    soma: int = 0

    while contador <= numero:
        soma += contador
        contador += 1

    print(f"A soma é {soma}.")


def exercicio_20_senha_while():
    senha: str = input("Digite a senha: ")

    while senha != "1234":
        print("Senha incorreta. Tente novamente.")
        senha = input("Digite a senha: ")

    print("Acesso permitido.")


def exercicio_21_menu_simples():
    opcao: int = -1

    while opcao != 0:
        print("1 - Mostrar mensagem de boas-vindas")
        print("2 - Mostrar mensagem sobre Python")
        print("0 - Sair")

        opcao = int(input("Escolha uma opção: "))

        if opcao == 1:
            print("Bem-vindo!")
        elif opcao == 2:
            print("Python é uma linguagem de programação.")
        elif opcao == 0:
            print("Programa encerrado.")
        else:
            print("Opção inválida.")


def exercicio_22_tabuada_while():
    numero: int = int(input("Digite um número: "))

    contador: int = 1

    while contador <= 10:
        resultado: int = numero * contador
        print(f"{numero} x {contador} = {resultado}")
        contador += 1


def exercicio_23_somar_ate_zero():
    numero: int = int(input("Digite um número: "))
    soma: int = 0

    while numero != 0:
        soma += numero
        numero = int(input("Digite um número: "))

    print(f"A soma dos números digitados é {soma}.")


def exercicio_24_contar_positivos():
    numero: int = int(input("Digite um número: "))
    quantidade_positivos: int = 0

    while numero != 0:
        if numero > 0:
            quantidade_positivos += 1

        numero = int(input("Digite um número: "))

    print(f"Quantidade de números positivos: {quantidade_positivos}")


def exercicio_25_maior_numero():
    contador: int = 1
    maior: int = 0

    while contador <= 5:
        numero: int = int(input("Digite um número: "))

        if contador == 1:
            maior = numero
        elif numero > maior:
            maior = numero

        contador += 1

    print(f"O maior número digitado foi {maior}.")


def exercicio_26_media_notas_while():
    contador: int = 1
    soma: float = 0

    while contador <= 4:
        nota: float = float(input("Digite a nota: "))
        soma += nota
        contador += 1

    media: float = soma / 4

    print(f"A média do aluno é {media}.")


def exercicio_27_senha_tentativas():
    tentativas: int = 1
    acertou: bool = False

    while tentativas <= 3 and acertou == False:
        senha: str = input("Digite a senha: ")

        if senha == "1234":
            acertou = True
            print("Acesso permitido.")
        else:
            print("Senha incorreta.")

        tentativas += 1

    if acertou == False:
        print("Acesso bloqueado.")


def exercicio_28_validar_idade():
    idade: int = int(input("Digite sua idade: "))

    while idade < 0 or idade > 120:
        print("Idade inválida. Digite novamente.")
        idade = int(input("Digite sua idade: "))

    print("Idade cadastrada com sucesso.")


def exercicio_29_adivinhar_numero():
    numero_secreto: int = 7

    numero: int = int(input("Digite um número: "))

    while numero != numero_secreto:
        if numero > numero_secreto:
            print("O número secreto é menor.")
        else:
            print("O número secreto é maior.")

        numero = int(input("Digite um número: "))

    print("Parabéns, você acertou!")


def exercicio_30_menu_operacoes():
    opcao: int = -1

    while opcao != 0:
        print("1 - Somar dois números")
        print("2 - Subtrair dois números")
        print("3 - Multiplicar dois números")
        print("0 - Sair")

        opcao = int(input("Escolha uma opção: "))

        if opcao == 1:
            numero1: float = float(input("Digite o primeiro número: "))
            numero2: float = float(input("Digite o segundo número: "))
            print(f"Resultado: {numero1 + numero2}")

        elif opcao == 2:
            numero1: float = float(input("Digite o primeiro número: "))
            numero2: float = float(input("Digite o segundo número: "))
            print(f"Resultado: {numero1 - numero2}")

        elif opcao == 3:
            numero1: float = float(input("Digite o primeiro número: "))
            numero2: float = float(input("Digite o segundo número: "))
            print(f"Resultado: {numero1 * numero2}")

        elif opcao == 0:
            print("Programa encerrado.")

        else:
            print("Opção inválida.")



exercicio_30_menu_operacoes()










