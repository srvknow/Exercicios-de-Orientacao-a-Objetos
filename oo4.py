import numpy as np

class BaseDados:
    def __init__(self,lista_de_numeros):
        self.lista_de_numeros = lista_de_numeros 

class AnaliseEstatistica:
    def __init__(self):
        self.__lista_de_dados = None

    def set_lista(self, lista):
        self.__lista_de_dados = BaseDados(lista).lista_de_numeros
        print(self.__lista_de_dados)
        
    def calcula_media(self):
        print(np.mean(self.__lista_de_dados))
    
    def calcula_mediana(self):
        print(np.median(self.__lista_de_dados))

    def calcula_moda(self):
        valores, contagens = np.unique(self.__lista_de_dados, return_counts=True)
        print(valores[np.argmax(contagens)])

E = AnaliseEstatistica()
E.set_lista([1,2,3,3])
E.calcula_moda()