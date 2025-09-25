class Bike:
    def __init__(self, cor,tamanho,marca):
        self.cor = cor
        self.tamanho = tamanho
        self.marca = marca
    
    def solicitar(self):
        print("as características da bike são:", "\ncor:", self.cor, "\ntamanho: ", self.tamanho, "\nmarca:", self.marca )
    

bmx = Bike("azul,", "grande,", "bmx.")
bmx.solicitar()
soul = Bike("preta, ", "média,", "soul")
soul.solicitar()