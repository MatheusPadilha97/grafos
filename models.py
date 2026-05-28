from validacoes import validacao_conexao

class Grafo:
    def __init__(self):
        self.cidades = []
        self.conexoes = []

    def info_cidades(self):
        print("\nCIDADES:")
        cidades_ordenada = sorted(self.cidades, 
                                     key=lambda x: 
                                      x.nomeCidade)
        for cidade in cidades_ordenada:
            print(f"- {cidade.nomeCidade}")

    def info_conexoes(self):
        print("\nCONEXÕES:")
        conexoes_ordenadas = sorted(self.conexoes, 
                                     key=lambda x: 
                                     x.distancia)
        for conexao in conexoes_ordenadas:
            print(f"- {conexao.cidade1} <-> "
                  f"{conexao.cidade2} | "
                  f"Distância: {conexao.distancia}Km")
            
    def cadastra_cidade(self, cidade):
        flag_cadastro = True
        count_cidade_cadastrada = 0
        for cidade_existente in self.cidades:
            if cidade_existente.nomeCidade == cidade.nomeCidade:
                print(f"\nValor inválido. A cidade de {cidade.nomeCidade} "
                      "já está cadastrada.")
                count_cidade_cadastrada += 1
        if count_cidade_cadastrada == 0:
            self.cidades.append(cidade)

    def cadastra_conexao(self, conexao):
        valida_conexao = validacao_conexao(self.cidades, 
                                           self.conexoes, conexao)
        if valida_conexao:
            self.conexoes.append(conexao)
            print(f"\nConexão entre {conexao.cidade1} e {conexao.cidade2} "
                  "cadastrada com sucesso!\n")
            for cidade in self.cidades:
                if cidade.nomeCidade == conexao.cidade1: 
                    cidade.conexoes.append(conexao)
                    cidade.vizinhanca.append((Vertice(conexao.cidade2),
                                                   conexao.distancia))
                elif cidade.nomeCidade == conexao.cidade2:
                    cidade.conexoes.append(conexao)
                    cidade.vizinhanca.append((Vertice(conexao.cidade1),
                                                   conexao.distancia))


class Vertice:
    def __init__(self, nome):
        self.nomeCidade = nome
        self.vizinhanca = []
        self.conexoes = []

    def info_vizinhos(self):
        print(f"\nCIDADES VIZINHAS DE {self.nomeCidade}:")
        vizinhanca_ordenada = sorted(self.vizinhanca, 
                                     key=lambda x: 
                                     (x[1],
                                      x[0].nomeCidade))
        for vizinho in vizinhanca_ordenada:
            print(f"- Cidade: {vizinho[0].nomeCidade} | " 
                  f" Distância: {vizinho[1]}km")  
            
    def info_conexoes(self):
        print(f"\nCONEXÕES DE {self.nomeCidade}:")
        conexoes_ordenadas = sorted(self.conexoes, 
                                     key=lambda x: 
                                     x.distancia)
        for conexao in conexoes_ordenadas:
            if ((conexao.cidade1 != self.nomeCidade) and
                 (conexao.cidade2 == self.nomeCidade)):
                 print(f"- Cidade: {conexao.cidade1} | " 
                  f" Distância: {conexao.distancia}km")
            elif ((conexao.cidade2 != self.nomeCidade) and
                  (conexao.cidade1 == self.nomeCidade)):
                print(f"- Cidade: {conexao.cidade2} | " 
                    f" Distância: {conexao.distancia}km")
        
    def info_vertice(self):
        print(f"\nCIDADE: {self.nomeCidade}")
        self.info_vizinhos()
        self.info_conexoes()


class Aresta:
    def __init__(self, cidade1, cidade2, distancia):
        self.cidade1 = cidade1
        self.cidade2 = cidade2
        self.distancia = distancia
    
    def info_aresta(self):
        print(f"Cidade 1: {self.cidade1.nomeCidade} |"
              f"Cidade 2: {self.cidade2.nomeCidade} |"
              f"Distância: {self.distancia}")