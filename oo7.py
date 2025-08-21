
class FormaGeometrica:

    def calcular_area(self):
        pass

class Quadrado(FormaGeometrica):
    
    def __init__(self, lado):
        self.lado = lado

    def calcular_area(self):
        A = self.lado ** 2
        print(f'Valor da área {A}')

class Triangulo(FormaGeometrica):
    
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_area(self):
        A = self.base * self.altura
        print(f'Valor da área {A}')

class Circulo(FormaGeometrica):
    
    def __init__(self, raio):
        self.raio = raio

    def calcular_area(self):
        A = 3.14 * (self.raio**2)
        print(f'Valor da área aproximada {A}')

C = Circulo(2)
C.calcular_area()
