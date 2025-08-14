
class ContaCorrente:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo
    
    def depositar(self, valor):
        self.saldo = self.saldo + valor
        #print(self.saldo)

    def sacar(self, valor):
        self.saldo = self.saldo - valor
        #print(self.saldo)

    def extrato(self):
        print(self.saldo)

E = ContaCorrente('V', 10)
E.depositar(1000)
E.extrato()