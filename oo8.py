
class Funcionario:
    def calcular_pagamento(self):
        pass

class FuncionarioCLT(Funcionario):
    def __init__(self, salario):
        self.__salario = salario

    def set_salario(self, valor):
        self.__salario  = valor

    def get_salario(self):
        print(self.__salario)

    def calcular_pagamento(self):
        print(f'Valor do pagamento: {self.__salario}')

class FuncionarioPJ(Funcionario):
    def __init__(self, valor_da_hora,horas_trabalhadas):
        self.__valor_da_hora = valor_da_hora
        self.__horas_trabalhadas = horas_trabalhadas

    def set_valor_da_hora(self, valor):
        self.__valor_da_hora  = valor

    def get_valor_da_hora(self):
        print(self.__valor_da_hora)

    def set_horas_trabalhadas(self, valor):
        self.__horas_trabalhadas  = valor

    def get_horas_trabalhadas(self):
        print(self.__horas_trabalhadas)

    def calcular_pagamento(self):
        p = self.__valor_da_hora * self.__horas_trabalhadas
        print(f'Valor do pagamento: {p}')

F = FuncionarioPJ(50,120)
F.calcular_pagamento()