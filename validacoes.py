def validacao_nome_cidade(cidade):
    nome_cidade_frag = cidade.replace("-", " ").split()
    if len(cidade) > 0 and all(palavra.isalpha() for palavra in nome_cidade_frag):
        return True
    else:
        print("\nValor inválido. O nome da cidade deve conter apenas letras e não pode ser vazio.")
        return False


def validacao_km(valor):                                           
    try:
        if float(valor) <= 0:
                raise ValueError
        else:
            return True              
    except ValueError:
            print("\nValor inválido. O valor deve ser numérico e positivo.")
            return False
    

def validacao_menu(opcao):    
     if opcao not in ["1", "2", "3", "4", "5", "6"]:
        print("\nOpção inválida. Por favor, escolha uma opção válida.")
        return False
     else:        
        return True
     

def valida_cidade_existente(lista_cidades, cidade):
    count_cidade_cadastrada = 0
    for cidade_cadastrada in lista_cidades:
        if cidade == cidade_cadastrada.nomeCidade:
            count_cidade_cadastrada += 1
    if count_cidade_cadastrada > 0:
        return True 
    else:
        print(f"\nA cidade {cidade} não está cadastrada, "
              "cadastre-a selecionando a opção 1 no menu principal.")
        return False
    

def validacao_conexao(lista_cidades, lista_conexoes, conexao):
    flag_conexao = False
    valida_cidade1 = valida_cidade_existente(lista_cidades, conexao.cidade1)
    valida_cidade2 = valida_cidade_existente(lista_cidades, conexao.cidade2)
    
    if valida_cidade1 and valida_cidade2:
        count_conexao_existente = 0
        for conexao_existente in lista_conexoes:
                if ((conexao_existente.cidade1 == conexao.cidade1 and 
                    conexao_existente.cidade2 == conexao.cidade2) or 
                    (conexao_existente.cidade1 == conexao.cidade2 and 
                    conexao_existente.cidade2 == conexao.cidade1)):
                    print(f"\nValor inválido. A conexão entre {conexao.cidade1} e "
                        f"{conexao.cidade2} já está cadastrada.\n")
                    count_conexao_existente += 1
        if count_conexao_existente == 0:
            flag_conexao = True
        return flag_conexao
    
