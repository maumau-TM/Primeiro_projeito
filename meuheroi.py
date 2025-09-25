class Livro:
    def __init__(self, titulo, autor, ano_pub, preco, quantidade):
        self.titulo = titulo
        self.autor = autor
        self.ano_pub = ano_pub
        self.preco = preco
        self.quantidade = quantidade
    
    def exibir_dados(self):
        print(f"Título: {self.titulo} \nAutor: {self.autor} \nAno de publicação: {self.ano_pub} \nPreço: {self.preco} \nQuantidade: {self.quantidade}")

    def vender(self, quantidade_venda):
        if quantidade_venda <= self.quantidade:
            self.quantidade -= quantidade_venda
            print(f"Venda realizada com sucesso! Restam {self.quantidade} unidades no estoque.")
        else:
            print("Erro: estoque insuficiente para realizar a venda.")

    def adicionar_estoque(self, quantidade_adicionada):
        self.quantidade += quantidade_adicionada
        print(f"{quantidade_adicionada} unidades adicionadas ao estoque.")
        print(f"Novo total do estoque é: {self.quantidade}")


# Exemplo de uso
livro1 = Livro("1984", "Mark Manson", "2016", 20 , 45)
livro1.vender(5)  # Venda de 5 unidades
livro1.exibir_dados()
livro1.adicionar_estoque(10)
