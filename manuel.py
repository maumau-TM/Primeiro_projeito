
class Caneta:
    def __init__(self, modelo, cor, marca):
        self.modelo = modelo
        self.marca = marca
        self.cor = cor

    def solicitar (self):

            print("As características da caneta solicitada são: ",  self.modelo, self.cor, self.marca)

bic = Caneta("Ponta fina", "Azul", "BIC")
bic.solicitar()
            
fabercastel = Caneta("Ponta grossa,", "Vermelho e", "Faber Castell")
fabercastel.solicitar()