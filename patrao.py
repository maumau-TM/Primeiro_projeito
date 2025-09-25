class Funcionarios :
    def __init__(self, nome, cpf):
        self.nome = nome
        self.__cpf = cpf 

    def exibir_dados(self):
        print(f"Nome: {self.nome}, CPF :{self.__cpf}")
f = Funcionarios("carlão", "123.456.789-42")
print(f._Funcionarios__cpf)