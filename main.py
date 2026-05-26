from validacoes import (validacao_cidade, validacao_km)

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
        self.cidades.append(cidade)

    def cadastra_conexao(self, conexao):
        self.conexoes.append(conexao)
        for cidade in self.cidades:
            if cidade.nomeCidade == conexao.cidade1: 
                cidade.conexoes.append(conexao)
                cidade.vizinhanca.append((Vertice(conexao.cidade2), conexao.distancia))
            elif cidade.nomeCidade == conexao.cidade2:
                cidade.conexoes.append(conexao)
                cidade.vizinhanca.append((Vertice(conexao.cidade1), conexao.distancia))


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
            print(f"\n- Cidade: {vizinho[0].nomeCidade} | " 
                  f" Distância: {vizinho[1]}km")  
            
    def info_conexoes(self):
        print(f"\nCONEXÕES DE {self.nomeCidade}:")
        conexoes_ordenadas = sorted(self.conexoes, 
                                     key=lambda x: 
                                     x.distancia)
        for conexao in conexoes_ordenadas:
            if conexao.cidade1 != self.nomeCidade and conexao.cidade2 == self.nomeCidade:
                 print(f"- Cidade: {conexao.cidade1} | " 
                  f" Distância: {conexao.distancia}km")
            elif conexao.cidade2 != self.nomeCidade and conexao.cidade1 == self.nomeCidade:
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


if __name__ == "__main__":
    grafo = Grafo()

    flag_sistema = True

    while flag_sistema:
        print("\n--SISTEMA DE GRAFOS--\n"
              "\nDIGITE UMA DAS OPÇÕES ABAIXO PARA CONTINUAR:")
        menu = input("1. CADASTRAR CIDADE"
                      "\n2. CADASTRAR CONEXÃO"
                      "\n3. LISTAR CIDADES"
                      "\n4. LISTAR CONEXÕES"
                      "\n5. LISTAR CIDADES VIZINHAS"
                      "\n6. SAIR\n").strip()
        
        if menu == "1":
            flag_cidade = True
                
            print("\nCADASTRO DE CIDADE:")
            while flag_cidade:
                nome_cidade = input("\nDigite o nome da cidade: ").strip().upper()
                if validacao_cidade(nome_cidade):
                    grafo.cadastra_cidade(Vertice(nome_cidade))
                    selecao_cidade = input(f"Deseja cadastrar outra cidade? (S/N): ").strip().upper()
                    if selecao_cidade == "N":
                        flag_cidade = False
                else:
                    print("\nCadastro de cidade cancelado devido ao nome inválido.")
                    flag_cidade = False

        if menu == "2":
            flag_conexao = True
            print("----------------------------------------------------------------")
            print("\nCADASTRO DE CONEXÃO:")
            grafo.info_cidades()
            while flag_conexao:
                cidade1 = input("\nDigite o nome da primeira cidade: ").strip().upper()
                cidade2 = input("Digite o nome da segunda cidade: ").strip().upper()
                distancia = input("Digite a distância em Km entre as cidades: ")
                if validacao_km(distancia):
                    grafo.cadastra_conexao(Aresta(cidade1, cidade2, distancia))
                    selecao_conexao = input(f"Deseja cadastrar outra " 
                                        "conexão? (S/N): ").strip().upper()
                    if selecao_conexao == "N":
                        flag_conexao = False
                else:
                    print("\nCadastro de conexão cancelado devido a distância inválida.")
                    flag_conexao = False
                
        if menu == "3":
            print("----------------------------------------------------------------")
            grafo.info_cidades()

        if menu == "4":
            print("----------------------------------------------------------------")
            print("\nLISTA DE CONEXÕES:")
            menu = input("\n1- Listar as todas as conexões "
                         "\n2- Listar conexões de uma cidade específica? ").strip().upper()
            if menu == "1":
                grafo.info_conexoes()
            elif menu == "2":
                grafo.info_cidades()
                cidade_especifica = input("\nDigite o nome da cidade: ").strip().upper()
                for cidade in grafo.cidades:
                    if cidade.nomeCidade == cidade_especifica:
                        cidade.info_conexoes()

        if menu == "5":
            print("----------------------------------------------------------------")
            grafo.info_cidades()
            cidade_vizinha = input("\nDigite o nome da cidade para listar " 
                                    "as suas vizinhas: ").strip().upper()
            for cidade in grafo.cidades:
                if cidade.nomeCidade == cidade_vizinha:
                    cidade.info_vizinhos()

        if menu == "6":
            print("\nENCERRANDO O SISTEMA...")
            flag_sistema = False