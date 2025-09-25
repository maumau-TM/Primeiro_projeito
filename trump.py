class Pessoa:
    def __init__(self,nome):
        self.nome = nome # Atributo Público

p = Pessoa("Ana")
print(p.nome) #Acessando de fora
p.nome = "Ana Silva" # modificando de fora
print(p.nome)