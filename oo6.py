class Funcionario:
    def __init__(self, nome, idade, salario):
        self.__nome = nome
        self.__idade = idade
        self.__salario = salario

    def set_idade(self,num):
        self.__idade = num
    
    def get_idade(self):
        print(self.__idade)
    
    def set_salario(self,num):
        self.__salario = num

    def get_salario(self):
        print(self.__salario)

class Professor(Funcionario):
    def __init__(self, disciplina):
        self.__disciplina = disciplina

    def set_disciplina(self, disc):
        self.__disciplina = disc
    
    def get_disciplina(self):
        print(self.__disciplina)

F = Funcionario('V',20,1000)
P = Professor(F)
P.set_disciplina('Música')
P.get_disciplina()