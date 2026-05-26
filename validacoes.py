import math 

def validacao_cidade(cidade):
    if len(cidade) > 0 and math.isnan(float(cidade)):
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