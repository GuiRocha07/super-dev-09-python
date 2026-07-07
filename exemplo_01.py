import os
import time


def exemplo_string():
    # Declarando uma variável do tipo string
    nome_livro_comeco: str = "harry potter"
    nome_livro_final: str = "As reliquias da morte"
    #Declarando uma string e armazenando a concatenação 
    # title => Pescal Case
    # upper => Maiúscula Upper Case
    # lower => Minúscula Lower Case
    # capitalize => Primeira letra maiúscula
    nome_livro: str = nome_livro_comeco.title() + " e " + nome_livro_final.upper()
    print("Livro das filhas da Miranda: " + nome_livro)

def primeiro_exemplo():
    print("Olá, mundo!")
    fruta: str = "Abacate"
    carro: str = "Fusca"
    quantidade_frutas: int = 6
    preco_unitario_fruta: float = 2.53
    print("Fruta: " + fruta)
    print("Quantidade: " + str(quantidade_frutas))
    print("Preço unitário: " + str(preco_unitario_fruta))
    print("Preço total: " + str(quantidade_frutas * preco_unitario_fruta))
    print("O carro " + carro + " comprou a fruta: " + fruta)

    
def exemplo_solicitar_dados():
    # Convertendo para letra maiúscula o que o usuário digitar
    # Removendo os espaços do comeco e do fim 
    console: str = input("Digite o nome do console: ").upper().strip()
    quantidade: int = int(input("Digite a quantidade de consoles: "))

    preco : float = 0
    if console == "XBOX":
        preco = 6696.00
    #elif é o mesmo que else if
    elif console == "PS5":
        preco = 4277.00
    else:
        print("Console invalido")
        return
    
    print("Preco:", preco)
    print("Quantidade:", quantidade)
    print("Total:", preco * quantidade)

def exemplo_if_alunos():
    # Float (....) é a forma que convetemos de string para float
    nota1: float = float(input("Digite a nota 1: "))
    nota2: float = float(input("Digite a nota 2: "))
    nota3: float = float(input("Digite a nota 3: "))
    media: float = (nota1 + nota2 + nota3) / 3

    # Boll é boolean (True ou False)
    aprovado: bool = False 
    if media >= 6 and media <= 10:
        aprovado = True

    else:
        aprovado = False

    print("Média:", media)
    
    if aprovado == True:
        print("Aprovado: Sim")
    else:
        print("Aprovado: Não")


def exemplo_while():
    def contar_ate_5():
        i = 0
        #Apresentar de 0 até 4
        while i < 5:
            print(i)
            # i = i + 1 Incrementar
            i += 1

def contagem_regressiva():
    i = 5
    print("Contagem regressiva")
    while i > 0:
        print(i)
        # i = i - 1 Decrementar
        i -= 1


def solicitar_dados():
    i = 0
    total_mensal_salarios = 0
    while i < 3 :
        jogador: str = input("Digite o nome do jogador: ")
        posicao: str = input("Digite a posição do jogador: ")
        salario_anual: float = float(input("Digite o salário anual do jogador: "))

        salario_mensal = salario_anual / 12
        #Separator permite mudar o comportamento de como será concatenado os dados dos print 
        # end permite mudar o que acontece depois que terminou de imprimir no terminal 
        print("Jogador: ", jogador, "ganha R$", salario_mensal, "por mês", sep=" ", end="\n\n\n\n")
        total_mensal_salarios += salario_mensal
        i += 1
        print("Total mensal de salários: R$", total_mensal_salarios)

    def escrever_arquivo_copa_mundo():
        #Criar arquivo CSV com os dados que o usuário digitar 
        texto_arquivo: str = "Time1;Time2;Placar\n"

        i = 0
        while i < 3:
            time1: str = input("Digite o nome do time 1: ")
            time1_gols: int = int(input("Gols " + time1 + ": "))

            time2: str = input("Digite o nome do time 2: ")
            time2_gols: int = int(input("Gols " + time2 + ": "))

            placar = str(time1_gols) + " x " + str(time2_gols)

            # texto_arquivo = texto_arquivo + time1 + ";" + time2 + ";" + placar + "\n"
            # Interpolação de string (Forma simplificada da linha de cima )
            texto_arquivo += f"{time1};{time2};{placar}\n"
            print("\n\n\n")

            if time1_gols > time2_gols:
                print(f"Resultado: {time1} venceu")
            elif time2_gols > time1_gols:
                print(f"Resultado: {time2} venceu")
            else:
                print("Resultado: Empate")

            time.sleep(2)

            limpar_terminal = input("Deseja limpar o terminal? (y/n): ")
            if limpar_terminal == "y":
                os.system("cls")  # Limpar o terminal no Windows
                i = 1 + 1 

                # Criar arquivo em python 

                with open("placar.csv", "w", encoding="utf-8") as arquivo:
                    arquivo.write(texto_arquivo)
                    print("Arquivo 'placar.csv' criado com sucesso!"),

    escrever_arquivo_copa_mundo()


def exemplo_if():
    pass

exemplo_solicitar_dados()

    