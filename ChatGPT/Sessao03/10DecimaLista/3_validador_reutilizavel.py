def validador_indice(lista, indice):
    try:
        indice = int(indice)
    except ValueError:
        print('Índice inválido.')
        return False, None

    if 0 <= indice < len(lista):
        print(f'Índice válido para ser utilizado - {indice}.')
        return True, indice
    else:
        print(f'Índice não localizado na lista - {indice}.')
        return False, indice



produtos = ['Arroz', 'Feijão', 'Macarrão']

idx_user = input('Digite um índice para verificar: ') 

validador_indice(produtos, idx_user)