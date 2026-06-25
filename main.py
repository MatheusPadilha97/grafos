from models import (Grafo, Vertice, Aresta)
from persistencia import (upload_dados_grafo, download_dados_grafo)
from validacoes import (validacao_conexao, validacao_nome_cidade, validacao_km, 
                        validacao_menu, valida_cidade_existente)


if __name__ == "__main__":
    grafo = Grafo()
    download_dados_grafo(grafo)
    flag_sistema = True

    while flag_sistema:
        print("\n------------------------------------"
                  "----------------------------")
        print("\n--SISTEMA DE GRAFOS--\n"
              "\nDIGITE UMA DAS OPÇÕES ABAIXO PARA CONTINUAR:")
        menu = input("1. CADASTRAR CIDADE"
                      "\n2. CADASTRAR CONEXÃO"
                      "\n3. LISTAR CIDADES"
                      "\n4. LISTAR CONEXÕES"
                      "\n5. LISTAR CIDADES VIZINHAS"
                      "\n6. SAIR\n").strip()
        
        flag_menu = validacao_menu(menu)
        
        if flag_menu and menu == "1":
            flag_cidade = True
            print("------------------------------------"
                  "----------------------------")  
            print("\nCADASTRO DE CIDADE:")
            while flag_cidade:
                nome_cidade = input("\nDigite o nome da cidade: ").strip().upper()
                valida_nome_cidade = validacao_nome_cidade(nome_cidade)
                if valida_nome_cidade:
                    grafo.cadastra_cidade(Vertice(nome_cidade))
                    selecao_cidade = input(f"Deseja cadastrar outra " 
                                           "cidade? (S/N): ").strip().upper()
                    if selecao_cidade in ["S", "N"]:
                        if selecao_cidade == "N":
                            flag_cidade = False
                    else:
                        print("\nOpção inválida! Retornando ao menu principal.")
                        flag_cidade = False
                else:
                    print("\nCadastro de cidade cancelado devido ao nome inválido. " 
                            "Retornando ao menu principal.")
                    flag_cidade = False

        if flag_menu and menu == "2":
            flag_conexao = True
            print("------------------------------------"
                  "----------------------------")  
            print("\nCADASTRO DE CONEXÃO:")
            grafo.info_cidades()
            while flag_conexao:
                cidade1 = input("\nDigite o nome da primeira cidade: ").strip().upper()
                cidade2 = input("Digite o nome da segunda cidade: ").strip().upper()
                distancia = input("Digite a distância em Km entre as cidades: ")
                if validacao_km(distancia):
                    valida_conexao = validacao_conexao(grafo.cidades, grafo.conexoes, 
                                              Aresta(cidade1, cidade2, distancia))
                    if valida_conexao:
                        grafo.cadastra_conexao(Aresta(cidade1, cidade2, distancia))
                        print(f"\nConexão entre {cidade1} e {cidade2} "
                                "cadastrada com sucesso!\n")
                    else:
                        print(f"\nErro. Verifique se ambas as cidades já foram cadastradas, "
                              f"ou se a conexão entre {cidade1} e {cidade2} já existe.\n")
                    selecao_conexao = input(f"Deseja cadastrar outra " 
                                        "conexão? (S/N): ").strip().upper()
                    if selecao_conexao in ["S", "N"]:
                        if selecao_conexao == "N":
                            flag_conexao = False
                    else:
                        print("\nOpção inválida! Retornando ao menu principal.")
                        flag_conexao = False
                else:
                    print("\nCadastro de conexão cancelado devido a distância inválida.")
                    flag_conexao = False
                
        if flag_menu and menu == "3":
            print("------------------------------------"
                  "----------------------------")  
            grafo.info_cidades()

        if flag_menu and menu == "4":
            print("------------------------------------"
                  "----------------------------")  
            print("\nLISTA DE CONEXÕES:")
            menu = input("\n1- Listar as todas as conexões "
                         "\n2- Listar conexões de uma cidade " 
                         "específica? ").strip().upper()
            if menu in ["1", "2"]:
                if menu == "1":
                    grafo.info_conexoes()
                elif menu == "2":
                    grafo.info_cidades()
                    cidade_especifica = input("\nDigite o nome da cidade: ").strip().upper()
                    valida_cidade_especifica = valida_cidade_existente(grafo.cidades, 
                                                                       cidade_especifica)
                    if valida_cidade_especifica:                                    
                        for cidade in grafo.cidades:
                            if cidade.nomeCidade == cidade_especifica:
                                cidade.info_conexoes()
                    else:
                        print(f"\nA cidade {cidade_especifica} não está cadastrada, "
                                "cadastre-a selecionando a opção 1 no menu principal.")
            else:
                print("\nOpção inválida. Por favor, escolha uma opção válida.")

        if flag_menu and menu == "5":
            print("------------------------------------"
                  "----------------------------")  
            grafo.info_cidades()
            cidade_vizinha = input("\nDigite o nome da cidade para listar " 
                                    "as suas vizinhas: ").strip().upper()
            valida_cidade_vizinha = valida_cidade_existente(grafo.cidades, 
                                                            cidade_vizinha)
            if valida_cidade_vizinha:
                for cidade in grafo.cidades:
                    if cidade.nomeCidade == cidade_vizinha:
                        cidade.info_vizinhos()
            else:
                print(f"\nA cidade {cidade_vizinha} não está cadastrada, "
                        "cadastre-a selecionando a opção 1 no menu principal.")

        if flag_menu and menu == "6":
            upload_dados_grafo(grafo)
            print("\nENCERRANDO O SISTEMA...")
            flag_sistema = False