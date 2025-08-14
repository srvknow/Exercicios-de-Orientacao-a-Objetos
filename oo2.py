import numpy as np

class SensorUmidade:
    def __init__(self, local, leitura):
        self.local = local # string
        self.leitura = leitura # lista com valores de 0 a 100
    
    def registrar(self, umidade):
        self.leitura.append(umidade)
        print(self.leitura) # Colocar o print separado depois definir o método

    def media(self):
        print(np.mean(self.leitura))

    def alerta(self):
        if self.leitura[-1] < 30:
            print('Alerta, umidade atual baixa')
        else:
            print('Umidade estável')

E = SensorUmidade('Campinas',[20,50])
E.registrar(29)
E.media() # Colocar o ()
E.alerta()