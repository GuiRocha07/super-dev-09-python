class Tenis:
    def __init__(self,modelo: str, tamanho: int, marca: str, valor: float):
        self.modelo = modelo
        self.tamanho = tamanho
        self.marca = marca
        self.valor = valor

    def apresentar_dados(self):
        print(f"Modelo: {self.modelo}")
        print(f"Tamanho: {self.tamanho}")
        print(f"Marca: {self.marca}")
        print(f"Valor: {self.valor:.2f}")
        print()

def exemplo_tenis():

    tenis1 = Tenis("Air Max", 42, "Nike", 699.90)
    tenis2 = Tenis("Ultraboost", 40, "Adidas", 799.90)
    tenis3 = Tenis("Classic", 43, "Puma", 399.90)

    tenis1.apresentar_dados()
    tenis2.apresentar_dados()
    tenis3.apresentar_dados()

class Aluno:

    # Construtor
    def __init__(self, nome: str, nota1: float, nota2: float):
        self.nome = nome
        self.nota1 = nota1
        self.nota2 = nota2

    def apresentar_dados(self):
        print(f"Nome: {self.nome}")
        print(f"Nota 1: {self.nota1}")
        print(f"Nota 2: {self.nota2}")
        print()

    def calcular_media(self):
        media = (self.nota1 + self.nota2) / 2
        print(f"Média: {media:.1f}")

    def apresentar_situacao(self):
        media = (self.nota1 + self.nota2) / 2

        if media >= 7:
            print("Situação: Aprovado")
        else:
            print("Situação: Reprovado")

        print()


def exemplo_aluno():

    aluno1 = Aluno("Guilherme", 8.5, 7.5)
    aluno2 = Aluno("João", 6.5, 8.5)
    aluno3 = Aluno("Pedro", 1.5, 9.5)

    aluno1.apresentar_dados()
    aluno1.calcular_media()
    aluno1.apresentar_situacao()

    aluno2.apresentar_dados()
    aluno2.calcular_media()
    aluno2.apresentar_situacao()

    aluno3.apresentar_dados()
    aluno3.calcular_media()
    aluno3.apresentar_situacao()

class Triangulo:

    # Construtor
    def __init__(self, base: float, altura: float, lado1: float, lado2: float, lado3: float):
        self.base = base
        self.altura = altura
        self.lado1 = lado1
        self.lado2 = lado2
        self.lado3 = lado3

    def apresentar_dados(self):
        print(f"Base: {self.base}")
        print(f"Altura: {self.altura}")
        print(f"Lado 1: {self.lado1}")
        print(f"Lado 2: {self.lado2}")
        print(f"Lado 3: {self.lado3}")
        print()

    def calcular_area(self):
        area = (self.base * self.altura) / 2
        print(f"Área: {area}")
        print()

    def verificar_equilatero(self):

        if self.lado1 == self.lado2 and self.lado2 == self.lado3:
            print("Triângulo equilátero")
        else:
            print("Triângulo não equilátero")

        print()


def exemplo_triangulo():

    triangulo1 = Triangulo(10, 8, 5, 5, 5)
    triangulo2 = Triangulo(12, 6, 4, 5, 6)

    triangulo1.apresentar_dados()
    triangulo1.calcular_area()
    triangulo1.verificar_equilatero()

    triangulo2.apresentar_dados()
    triangulo2.calcular_area()
    triangulo2.verificar_equilatero()

class Quadrado:

    # Construtor
    def __init__(self, lado: float):
        self.lado = lado

    def apresentar_dados(self):
        print(f"Lado: {self.lado}")
        print()

    def calcular_area(self):
        area = self.lado * self.lado
        print(f"Área: {area}")
        print()

    def calcular_perimetro(self):
        perimetro = self.lado * 4
        print(f"Perímetro: {perimetro}")
        print()


def exemplo_quadrado():

    quadrado1 = Quadrado(5)
    quadrado2 = Quadrado(8)

    quadrado1.apresentar_dados()
    quadrado1.calcular_area()
    quadrado1.calcular_perimetro()

    quadrado2.apresentar_dados()
    quadrado2.calcular_area()
    quadrado2.calcular_perimetro()
class Retangulo:

    # Construtor
    def __init__(self, base: float, altura: float):
        self.base = base
        self.altura = altura

    def apresentar_dados(self):
        print(f"Base: {self.base}")
        print(f"Altura: {self.altura}")
        print()

    def calcular_area(self):
        area = self.base * self.altura
        print(f"Área: {area}")
        print()

    def calcular_perimetro(self):
        perimetro = (self.base * 2) + (self.altura * 2)
        print(f"Perímetro: {perimetro}")
        print()


def exemplo_retangulo():

    retangulo1 = Retangulo(10, 5)
    retangulo2 = Retangulo(8, 4)

    retangulo1.apresentar_dados()
    retangulo1.calcular_area()
    retangulo1.calcular_perimetro()

    retangulo2.apresentar_dados()
    retangulo2.calcular_area()
    retangulo2.calcular_perimetro()

import math


class Circulo:

    # Construtor
    def __init__(self, raio: float):
        self.raio = raio

    def apresentar_dados(self):
        print(f"Raio: {self.raio}")
        print()

    def calcular_area(self):
        area = math.pi * (self.raio ** 2)
        print(f"Área: {area:.2f}")
        print()

    def calcular_circunferencia(self):
        circunferencia = 2 * math.pi * self.raio
        print(f"Circunferência: {circunferencia:.2f}")
        print()


def exemplo_circulo():

    circulo1 = Circulo(5)
    circulo2 = Circulo(8)

    circulo1.apresentar_dados()
    circulo1.calcular_area()
    circulo1.calcular_circunferencia()

    circulo2.apresentar_dados()
    circulo2.calcular_area()
    circulo2.calcular_circunferencia()

class Personagem:

    # Construtor
    def __init__(self, nome: str, vida: int, ataque: int):
        self.nome = nome
        self.vida = vida
        self.ataque = ataque

    def apresentar_dados(self):
        print(f"Nome: {self.nome}")
        print(f"Vida: {self.vida}")
        print(f"Ataque: {self.ataque}")
        print()

    def atacar(self, outro_personagem):
        outro_personagem.vida = outro_personagem.vida - self.ataque

        print(f"{self.nome} atacou {outro_personagem.nome}")
        print(f"Vida atual de {outro_personagem.nome}: {outro_personagem.vida}")
        print()


def exemplo_personagem():

    guerreiro = Personagem("Guerreiro", 100, 20)
    mago = Personagem("Mago", 80, 30)

    guerreiro.apresentar_dados()
    mago.apresentar_dados()

    guerreiro.atacar(mago)
    mago.atacar(guerreiro)

    guerreiro.apresentar_dados()
    mago.apresentar_dados()


exemplo_personagem()







