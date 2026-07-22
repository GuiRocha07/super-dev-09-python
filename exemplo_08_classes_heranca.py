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
    def __init__(
        self,
        nome: str,
        telefone: str,
        email: str
    ):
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
        "Carlos",
        "4799999-1111",
        "carlos@email.com",
        5500
    )

    aluno = Aluno(
        "Guilherme",
        "4798888-2222",
        "guilherme@email.com",
        8.5,
        7.0,
        9.5
    )

    professor.apresentar_dados()

    aluno.apresentar_dados()
    aluno.apresentar_media()


exemplo_heranca()