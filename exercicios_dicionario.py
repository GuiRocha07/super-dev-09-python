from typing import Dict, List

def exercicio01():

    paciente: Dict[str, str | int] = {}

    paciente["nome_paciente"] = "Guilherme Rocha"
    paciente["idade"] = 20

    print(f"Nome do paciente: {paciente['nome_paciente']}")
    print(f"Idade: {paciente['idade']}")


from typing import Dict

def exercicio02():

    aluno: Dict[str, str | int] = {}

    aluno["Nome"] = "Guilherme"
    aluno["Idade"] = 27
    aluno["Turma"] = "SuperDev 9"
    aluno["Curso"] = "Desenvolvimento de Software"

    print("Chaves do dicionário:")

    for chave in aluno.keys():
        print(chave)

def exercicio03():
    produtos: Dict[str, str | float]= {}

    produtos["Nome"] = "Notebook"
    produtos["Preço"] = "3500.00"
    produtos["Estoque"] = "8"
    produtos["Categoria"] = "Informática"

    print("Valores do dicionário:" )

    for valor in produtos.values():
        print(valor)

def exercicio04():

    funcionarios: Dict[str, str | float] = {}

    funcionarios["Nome"] = "Guilherme"
    funcionarios["Cargo"] = "Programador"
    funcionarios["Salário"] = "4500,00"
    funcionarios["Setor"] = "Tecnologia"

    print("Dicionário Dos Funcionarios :")

    for chave, valor in funcionarios.items():
        print(f"{chave}: {valor}")
        
def exercicio05():

    livro: dict[str, str | int] = {}

    livro["titulo"] = input("Digite o título do livro: ")
    livro["autor"] = input("Digite o autor do livro: ")
    livro["ano_publicacao"] = int(input("Digite o ano de publicação: "))
    livro["quantidade_paginas"] = int(input("Digite a quantidade de páginas: "))

    print("Dados do livro:")

    for chave, valor in livro.items():
        print(f"{chave}: {valor}")


def exercicio06():

    jogos: list[dict[str, str | int | float]] = [
        {
            "nome_jogo": "Gta 6",
            "genero": "Sobrevivência",
            "ano_lancamento": 2026,
            "preco": 999.90
        },
        {
            "nome_jogo": "FIFA 26",
            "genero": "Esporte",
            "ano_lancamento": 2025,
            "preco": 299.90
        }
    ]

    contador = 1

    for jogo in jogos:
        print(f"Jogo {contador}")
        print(f"Nome: {jogo['nome_jogo']}")
        print(f"Gênero: {jogo['genero']}")
        print(f"Ano de lançamento: {jogo['ano_lancamento']}")
        print(f"Preço: {jogo['preco']}")
        print()

        contador += 1

def obter_nomes_produtos(produtos):

    nomes: list[str] = []

    for produto in produtos:
        nomes.append(produto["nome"])

    return nomes


produtos = [
    {
        "nome": "Mouse",
        "preco": 80.00
    },
    {
        "nome": "Teclado",
        "preco": 150.00
    },
    {
        "nome": "Monitor",
        "preco": 950.00
    }
]

nomes = obter_nomes_produtos(produtos)

print(nomes)

def obter_produtos_com_estoque_baixo(produtos: list[dict[str, str | int | float]]) -> list[str]:

    produtos_estoque_baixo: list[str] = []

    for produto in produtos:

        if produto["estoque"] < 10:
            produtos_estoque_baixo.append(produto["nome"])

    return produtos_estoque_baixo


produtos = [
    {
        "nome": "Mouse",
        "preco": 80.00,
        "estoque": 5,
        "categoria": "Periféricos"
    },
    {
        "nome": "Teclado",
        "preco": 150.00,
        "estoque": 15,
        "categoria": "Periféricos"
    },
    {
        "nome": "Webcam",
        "preco": 250.00,
        "estoque": 3,
        "categoria": "Acessórios"
    },
    {
        "nome": "Monitor",
        "preco": 950.00,
        "estoque": 20,
        "categoria": "Monitores"
    }
]

resultado = obter_produtos_com_estoque_baixo(produtos)

print(resultado)

def obter_produtos_por_categoria(
    produtos: list[dict[str, str | int | float]],
    categoria_pesquisada: str
) -> list[str]:

    produtos_filtrados: list[str] = []

    for produto in produtos:

        if produto["categoria"] == categoria_pesquisada:
            produtos_filtrados.append(produto["nome"])

    return produtos_filtrados


produtos = [
    {
        "nome": "Mouse",
        "preco": 80.00,
        "estoque": 5,
        "categoria": "Informática"
    },
    {
        "nome": "Teclado",
        "preco": 150.00,
        "estoque": 15,
        "categoria": "Informática"
    },
    {
        "nome": "Monitor ",
        "preco": 950.00,
        "estoque": 8,
        "categoria": "Informática"
    },
    {
        "nome": "Cadeira Gamer",
        "preco": 1200.00,
        "estoque": 3,
        "categoria": "Móveis"
    }
]

categoria_pesquisada = "Informática"

resultado = obter_produtos_por_categoria(produtos, categoria_pesquisada)

print(resultado)


