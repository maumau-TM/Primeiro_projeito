class Livro:
    def __init__(self, titulo, autor, ano_pub):
        self.titulo = titulo
        self.autor = autor
        self.ano_pub = ano_pub
    
    def exibir_dados (self):
        print("Os dados do seu livro são: ", self.titulo, self.autor, self.ano_pub)

    
A_sutil_arte_de_meter_ofodase = Livro("A sutil arte de meter o fodase", "Kefera", "2016" )
A_sutil_arte_de_meter_ofodase.exibir_dados()
uma_vida_authentica = Livro("Uma vida authentica", "Authentic games", "anti ontem" )
uma_vida_authentica.exibir_dados()
como_eu_conheci_a_minha_mae = Livro("Como eu conheci a minha mãe", "Gustava Scat", "1516")
como_eu_conheci_a_minha_mae.exibir_dados()
comer_rezar_e_amar = Livro("comer rezar e amar", "Dalailama", "0000")
comer_rezar_e_amar.exibir_dados()
um_nove_oito_quatro = Livro("1984", "1984", "1984")