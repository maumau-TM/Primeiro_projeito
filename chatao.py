class Livro:
    def __init__(self, titulo, autor, ano_pub, preco, quantidade):
        self.titulo = titulo
        self.autor = autor
        self.ano_pub = ano_pub
        self.preco = preco
        self.quantidade = quantidade
    
    def exibir_dados (self):
        print(f"Titulo: {self.titulo} \n Autor: {self.autor} \n Ano de publicação: {self.ano_pub} \n Preço: {self.preco} \n quantidade: {self.quantidade}" )

    def vender (self, estoque):
        if estoque <= self.vender:
            estoque -= self.quantidade
            print("Venda realizada com sucesso")
        else:
            print("Erro")

    def adicionar_estoque (self, quantidade_vendas):
        self.quantidade += quantidade_vendas
        print(f"{quantidade_vendas} unidades adicionadas ao estoque")
        print(f"Novo total do estoque é: {self.quantidade}")


A_sutil_arte_de_meter_ofodase = Livro("A sutil arte de meter o fodase", "Kefera", "2016", "20 dol", 45 )
A_sutil_arte_de_meter_ofodase.vender(45)
