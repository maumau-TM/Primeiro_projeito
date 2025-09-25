class Conta:
    def __init__(self,saldo):
        self._saldo = saldo #Atributo protegido
c = Conta(100)
print(c._saldo) # funciona, mas é considerado uma má prática!