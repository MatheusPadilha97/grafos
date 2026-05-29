from validacoes import (validacao_conexao, valida_duplicidade)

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
        if len(self.conexoes) == 0:
            print("\nNão há conexões cadastradas.")
        else:
            print("\nCONEXÕES:")
            conexoes_ordenadas = sorted(self.conexoes, 
                                        key=lambda x: 
                                        x.distancia)
            for conexao in conexoes_ordenadas:
                print(f"- {conexao.cidade1} <-> "
                    f"{conexao.cidade2} | "
                    f"Distância: {conexao.distancia}Km")
            
    def cadastra_cidade(self, cidade):
        flag_cidade_cadastrada = valida_duplicidade(self.cidades, cidade)
        if not flag_cidade_cadastrada:
            self.cidades.append(cidade)
            print(f"\nCidade {cidade.nomeCidade} cadastrada com sucesso!\n")
        else:
            print(f"\nA cidade de {cidade.nomeCidade} "
                  "já está cadastrada.")
            

    def cadastra_conexao(self, conexao):
        valida_conexao = validacao_conexao(self.cidades, 
                                           self.conexoes, conexao)
        if valida_conexao:
            self.conexoes.append(conexao)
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
        if len(self.conexoes) == 0:
            print(f"\nA cidade {self.nomeCidade} não possui conexões cadastradas.")
        else:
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