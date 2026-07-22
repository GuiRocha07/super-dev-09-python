class Autor:

    # Construtor
    def __init__(
        self,
        nome: str,
        nacionalidade: str,
        ano_nascimento: int
    ):
        self.nome = nome
        self.nacionalidade = nacionalidade
        self.ano_nascimento = ano_nascimento

    def apresentar_dados(self):
        print("====== AUTOR ======")
        print(f"Nome: {self.nome}")
        print(f"Nacionalidade: {self.nacionalidade}")
        print(f"Ano de nascimento: {self.ano_nascimento}")
        print()

    def obter_descricao(self) -> str:
        descricao = f"{self.nome} - {self.nacionalidade}"

        return descricao


class Livro:

    # Construtor
    def __init__(
        self,
        titulo: str,
        quantidade_pag: int,
        ano_publicacao: int,
        autor: Autor
    ):
        self.titulo = titulo
        self.quantidade_pag = quantidade_pag
        self.ano_publicacao = ano_publicacao
        self.autor = autor

    def apresentar_dados(self):
        print("====== LIVRO ======")
        print(f"Título: {self.titulo}")
        print(f"Quantidade de páginas: {self.quantidade_pag}")
        print(f"Ano de publicação: {self.ano_publicacao}")
        print(f"Autor: {self.autor.obter_descricao()}")
        print()


def exemplo_autor_livro():

    autor1 = Autor(
        "George Orwell",
        "Britânico",
        1903
    )

    autor2 = Autor(
        "Machado de Assis",
        "Brasileiro",
        1839
    )

    livro1 = Livro(
        "1984",
        322,
        1949,
        autor1
    )

    livro2 = Livro(
        "Dom Casmurro",
        256,
        1899,
        autor2
    )

    autor1.apresentar_dados()
    autor2.apresentar_dados()

    livro1.apresentar_dados()
    livro2.apresentar_dados()



class Endereco:

    # Construtor
    def __init__(
        self,
        rua: str,
        numero: int,
        bairro: str,
        cidade: str,
        estado: str
    ):
        self.rua = rua
        self.numero = numero
        self.bairro = bairro
        self.cidade = cidade
        self.estado = estado

    def apresentar_dados(self):
        print("===== ENDEREÇO =====")
        print(f"Rua: {self.rua}")
        print(f"Número: {self.numero}")
        print(f"Bairro: {self.bairro}")
        print(f"Cidade: {self.cidade}")
        print(f"Estado: {self.estado}")
        print()

    def obter_endereco_completo(self) -> str:
        endereco_completo = (
            f"{self.rua}, {self.numero} - "
            f"{self.bairro} - "
            f"{self.cidade}/{self.estado}"
        )

        return endereco_completo