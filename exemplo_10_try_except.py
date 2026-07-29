def exemplo_sem_tratamento():
    print("Divisão: ", 10/2)
    print("Mensagem depois da divisão")
    # Lança a excessão: ZeroDivisionError: Division by zero


def exemplo_com_tratamento():
    try:
        print("Divisão: ", 10 / 2)
    except ZeroDivisionError:
        print("Não é possivel dividir um numero por zero")

    print("O programa continuou normalmente")


def exemplo_com_tratamento_conversao():
    numero_digitado: str = "2"
    try:
        #Converter de str para int 
        numero: int = int(numero_digitado)
        print("Numero digitado: ",numero)
    except ValueError:
        print("Texto digitado não é um número válido")
        #Print ("Não foi possivel converter o número para inteiro")
    print("Acabou")

# Ponto de entrada da aplicação,deve ter um unico da aplicação inteira
if __name__ == "__main__":
    exemplo_com_tratamento()