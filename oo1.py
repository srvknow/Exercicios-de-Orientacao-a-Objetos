import numpy as np

class SensorTemperatura:
    def __init__(self, local, temperatura):
        self.local = local
        self.temperatura = temperatura

    def registra_temperatura(self, temp):
        self.temperatura.append(temp)
        print(self.temperatura)   

    def calcula_media(self):
        print(np.mean(self.temperatura))

E = SensorTemperatura('Campinas',[18,20])
E.registra_temperatura(23)
E.calcula_media()

# Teste