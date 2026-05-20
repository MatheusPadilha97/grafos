class Grafo:
    def __init__(self):
        self.cidades = []
        self.conexoes = []

    def info_cidades(self):
        print("\nCIDADES:")
        for cidade in self.cidades:
            print(f"- {cidade.nomeCidade}")

    def info_conexoes(self):
        print("\nCONEXÕES:")
        for conexao in self.conexoes:
            print(f"- {conexao.cidade1.nomeCidade} <->"
                  f" {conexao.cidade2.nomeCidade}"
                  f" Distância: {conexao.distancia}")
            
    def cadastra_cidade(self, cidade):
        self.cidades.append(cidade)

    def cadastra_conexao(self, conexao):
        self.conexoes.append(conexao)


class Vertice:
    def __init__(self, nome):
        self.nomeCidade = nome
        self.vizinhanca = []
        self.conexoes = []

    def info_vizinhos(self):
        print(f"\nCIDADES VIZINHAS DE {self.nomeCidade}:")
        vizinhanca_ordenada = sorted(self.vizinhanca, 
                                     key=lambda x: 
                                     (x.distancia,
                                      x.nomeCidade))
        for vizinho in vizinhanca_ordenada:
            print(f"\n- Cidade: {vizinho.nomeCidade}" 
                  f" Distância: {vizinho.distancia}")  
            
    def info_conexoes(self):
        print(f"\nCONEXÕES DE {self.nomeCidade}:")
        conexoes_ordenadas = sorted(self.conexoes, 
                                     key=lambda x: 
                                     (x.distancia, 
                                      x.cidade2.nomeCidade))
        for conexao in conexoes_ordenadas:
            print(f"- Cidade: {conexao.cidade2.nomeCidade}" 
                  f" Distância: {conexao.distancia}")
    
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


if __name__ == "__main__":
    grafo = Grafo()

    cidade1 = Vertice("São Paulo")
    cidade2 = Vertice("Rio de Janeiro")
    cidade3 = Vertice("Belo Horizonte")

    grafo.cadastra_cidade(cidade1)
    grafo.cadastra_cidade(cidade2)
    grafo.cadastra_cidade(cidade3)

    conexao1 = Aresta(cidade1, cidade2, 430)
    conexao2 = Aresta(cidade1, cidade3, 586)
    conexao3 = Aresta(cidade2, cidade3, 434)

    grafo.cadastra_conexao(conexao1)
    grafo.cadastra_conexao(conexao2)
    grafo.cadastra_conexao(conexao3)

    grafo.info_cidades()
    grafo.info_conexoes()