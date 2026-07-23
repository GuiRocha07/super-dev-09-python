class Pessoa:
    def _init_(self, nome: str, sobrenome: str):
        self.nome = nome
        self.sobrenome = sobrenome

    def gerar_nome_completo(self):
        return f"{self.nome} {self.sobrenome}"

# Herança(inheritance) permite uma classe (filha) herdar da classe pai
class Funcionario(Pessoa):
    def _init_(self, nome: str, sobrenome: str, cargo: str):
        # super() permite ter acesso a propriedades e funções da classe pai
        super()._init_(nome, sobrenome)
        self.cargo = cargo

def exemplo_funcionario():
    pessoa = Pessoa("Ronaldo", "Fenomeno")
    print("Nome completo:", pessoa.gerar_nome_completo())

    funcionario = Funcionario("Lionel", "Messi", "Administrativo")
    print("Nome completo do funcionário:", funcionario.gerar_nome_completo())



"""
Criar uma classe Pessoa com os seguintes dados:
    - nome
    - numero telefone
    - email
    Criar uma função para apresentar todos os dados

Criar uma classe professor com os seguintes dados
    - nome
    - numero telefone
    - email
    - salario

    Herança de Pessoa
    Criar uma função para apresentar todos os dados

Criar uma classe Aluno com os seguints dados:
    - nome
    - numero telefone
    - email
    - nota 1
    - nota 2
    - nota 3

    Herança de Pessoa
    Criar uma função para apresentar todos os dados
    Criar uma função para apresentar a média
"""

class Pessoa:

    # Construtor
    def __init__(self, nome: str, telefone: str, email: str):
        
        self.nome = nome
        self.telefone = telefone
        self.email = email

    def apresentar_dados(self):
        print("===== PESSOA =====")
        print(f"Nome: {self.nome}")
        print(f"Telefone: {self.telefone}")
        print(f"E-mail: {self.email}")
        print()


class Professor(Pessoa):

    # Construtor 
    def __init__(
        self,
        nome: str,
        telefone: str,
        email: str,
        salario: float
    ):
        super().__init__(nome, telefone, email)
        self.salario = salario

    def apresentar_dados(self):
        print("===== PROFESSOR =====")
        print(f"Nome: {self.nome}")
        print(f"Telefone: {self.telefone}")
        print(f"E-mail: {self.email}")
        print(f"Salário: R$ {self.salario}")
        print()


class Aluno(Pessoa):

    # Construtor
    def __init__(
        self,
        nome: str,
        telefone: str,
        email: str,
        nota1: float,
        nota2: float,
        nota3: float
    ):
        super().__init__(nome, telefone, email)
        self.nota1 = nota1
        self.nota2 = nota2
        self.nota3 = nota3

    def apresentar_dados(self):
        print("===== ALUNO =====")
        print(f"Nome: {self.nome}")
        print(f"Telefone: {self.telefone}")
        print(f"E-mail: {self.email}")
        print(f"Nota 1: {self.nota1}")
        print(f"Nota 2: {self.nota2}")
        print(f"Nota 3: {self.nota3}")
        print()

    def apresentar_media(self):
        media = (self.nota1 + self.nota2 + self.nota3) / 3

        print(f"Média: {media:.2f}")
        print()


def exemplo_heranca():

    professor = Professor(
        "Francisco",
        "4799999-1111",
        "francisco@email.com",
        15500
    )

    aluno = Aluno(
        "Guilherme",
        "4798888-2222",
        "guilherme@email.com",
        7.5,
        9.0,
        7.5
    )

    professor.apresentar_dados()

    aluno.apresentar_dados()
    aluno.apresentar_media()



class Carro:

    # Construtor
    def __init__(self, marca: str, modelo: str):
        self.marca = marca
        self.modelo = modelo

    def apresentar_dados(self):
        print("===== CARRO =====")
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print()


class CarroEsportivo(Carro):

    # Construtor
    def __init__(self, marca: str, modelo: str, velocidade_maxima: int):
        super().__init__(marca, modelo)
        self.velocidade_maxima = velocidade_maxima

    def apresentar_dados(self):
        print("===== CARRO ESPORTIVO =====")
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Velocidade Máxima: {self.velocidade_maxima} km/h")
        print()


class CarroUtilitario(Carro):

    # Construtor
    def __init__(self, marca: str, modelo: str, capacidade_carga: int):
        super().__init__(marca, modelo)
        self.capacidade_carga = capacidade_carga

    def apresentar_dados(self):
        print("===== CARRO UTILITÁRIO =====")
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Capacidade de carga: {self.capacidade_carga} kg")
        print()


class Ferrari(CarroEsportivo):

    # Construtor
    def __init__(
        self,
        marca: str,
        modelo: str,
        velocidade_maxima: int,
        cor: str
    ):
        super().__init__(marca, modelo, velocidade_maxima)
        self.cor = cor

    def apresentar_dados(self):
        print("===== FERRARI =====")
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Velocidade Máxima: {self.velocidade_maxima} km/h")
        print(f"Cor: {self.cor}")
        print()


def exemplo_carros():

    carro = Carro(
        "Volkswagen",
        "Gol"
    )

    esportivo = CarroEsportivo(
        "Porsche",
        "911",
        330
    )

    utilitario = CarroUtilitario(
        "Fiat",
        "Strada",
        720
    )

    ferrari = Ferrari(
        "Ferrari",
        "F8 Tributo",
        340,
        "Vermelha"
    )

    carro.apresentar_dados()
    esportivo.apresentar_dados()
    utilitario.apresentar_dados()
    ferrari.apresentar_dados()


exemplo_carros()



