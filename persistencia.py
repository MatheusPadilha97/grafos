from models import (Aresta, Vertice)
from validacoes import (valida_duplicidade, validacao_conexao)


def upload_dados_grafo(grafo):
    with open("db.csv", "w", encoding="utf-8") as arquivo:
        for conexões in grafo.conexoes:
            linha = f"{conexões.cidade1},{conexões.cidade2},{conexões.distancia}\n"
            arquivo.write(linha)

def download_dados_grafo(grafo):
    try:
        with open("db.csv", "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                dados_linha = linha.strip().split(",")
                cidade1 = dados_linha[0].strip().upper()
                cidade2 = dados_linha[1].strip().upper()
                distancia = dados_linha[2].strip()

                valida_duplicidade_cidade1 = valida_duplicidade(grafo.cidades, 
                                                                Vertice(cidade1))
                valida_duplicidade_cidade2 = valida_duplicidade(grafo.cidades,
                                                                Vertice(cidade2))
                if not valida_duplicidade_cidade1: 
                    grafo.cidades.append(Vertice(cidade1))
                if not valida_duplicidade_cidade2:
                    grafo.cidades.append(Vertice(cidade2))

                valida_conexao = validacao_conexao(grafo.cidades, grafo.conexoes, 
                                              Aresta(cidade1, cidade2, distancia))
                if valida_conexao:
                    grafo.cadastra_conexao(Aresta(cidade1, cidade2, distancia))
    except FileNotFoundError:
        print("\nArquivo de dados não encontrado. Iniciando com um grafo vazio.")