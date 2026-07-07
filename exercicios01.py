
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
    












# CHAMADAS DAS FUNÇÕES
# Deixe apenas uma função descomentada para testar

# exercicio_01_mensagens()
# exercicio_02_variaveis()
# exercicio_03_input_nome()
# exercicio_04_dados_pessoais()
#exercicio_05_idade_int()
    exercicio_06_soma()     