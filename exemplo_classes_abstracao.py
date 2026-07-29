from abc import ABC, abstractmethod
from math import pi

"""
def somar(numero1: int, numero2: int) -> int:
    return numero1 + numero2

# Overload: (python n tem suporte)
def somar(numero1: int, numero2: int, numero3: int) -> int:
    return numero1 + numero2 + numero3
"""
# (......) Herança 
class FormaGeometrica(ABC):
    @abstractmethod
    def calcular_area(self) -> float:
        """
        Toda forma geométrica deverá implementar uma função para calcular a area 
        """
        pass


class Circulo(FormaGeometrica):
    def __init__(self, raio: float):
        self.raio = raio

    def calcular_area(self) -> float:
        area = pi * self.raio ** 2
        return area
    
class Quadrado(FormaGeometrica):
    def __init__(self, lado):
        self.lado = lado

    def calcular_area(self) -> float:
        return self.lado * self.lado
    
Circulo = Circulo(5)
print("Área do círculo: ", Circulo.calcular_area())

quadrado = Quadrado(4)
print("Área do quadrado: ", quadrado.calcular_area())

        
