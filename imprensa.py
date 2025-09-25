class Funcionarios:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario
        self.__cargo = "Funcionário"

    def get_cargo (self):
        return self.__cargo

    def promover (self):
        self.salario *= 1.1

    def exibir_informacoes(self):
        return [self.nome, self.__cargo, self.salario]


class Gerente(Funcionarios):
    def __init__(self, nome, salario, bonus):
        super().__init__(nome, salario)
        self._funcionario__cargo = "Gerente"
        self.__bonus = bonus

    def get_bonus (self,):
        return self.__bonus

    def set_bonus (self, novo_bonus):
        self.__bonus = novo_bonus

    def promover (self):
        aumento = self.salario * 0.15
        adicional_bonus = self.salario * (self.__bonus / 100)
        self.salario += aumento + adicional_bonus
    
# Criando um funcionário comum
func1 = Funcionarios("João Silva", 3000)

# Mostrar informações de um Funcionário
print("=== Informações do Funcionário ===")
exibir_informacoes_func1 = func1.exibir_informacoes()
print(exibir_informacoes_func1[0], exibir_informacoes_func1[1], exibir_informacoes_func1[2], sep='\n')