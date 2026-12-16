"""
Faça uma lista de compras com lista, o usuário deve ter a 
possibilidade de inserir, apagar e listar valores de uma
lista. Não permita que o programa quebre com erros de
índices inexistentes na lista.
"""
import os
def validacao_menu_main(escolha_user):
    if not escolha_user: # VALIDADOR CAMPO VAZIO
        os.system('cls')
        print('ERRO! Campo vazio.')
        return False, None

    try:# VALIDADOR DE INTEIRO
        escolha_user_conversion = int(escolha_user)
    except ValueError:
        os.system('cls')
        print('ERRO! Opção Inválida.')
        return False, None

    if not 1 <= escolha_user_conversion <=4:
        os.system('cls')
        print('ERRO! Não tem essa opção.')
        return False, None
    
    return True, escolha_user_conversion

def validador_new_product(new_product, lista):
    if not new_product:
        os.system('cls')
        return False

    lista.append(new_product)
    return True

def exclusao_item_list(product_for_delete):
    if not product_for_delete:
        os.system('cls')
        print('ERRO! Campo vazio!')
        return False, None

    try:
        num_delete = int(product_for_delete)
    except ValueError:
        os.system('cls')
        print('ERRO! Digite apenas número.')
        return False, None
        
    if not 0 <= num_delete < len(lista_de_compra):
        os.system('cls')
        print('Produto Inválido!')
        return False, None
    return True, num_delete

def lista_vazia(lista):
    if not lista_de_compra:
        return False
    return True

def view_list(lista):
    print('-'*20)
    for indice,itens in enumerate(lista_de_compra):
        print(f'{indice} - {itens}'.title())
    print('-'*20)












lista_de_compra = []
MENU_MAIN, ADD_PRODUCT, DELETE_PRODUCT, DISPLAY_PRODUCT, CLOSE_MENU,LINE_MENU = (f'{'menu principal'.upper():=^40}',f'{'adicionar produto'.upper():=^40}',
                                                     f'{'apagar produto'.upper():=^40}', f'{'Visualizar'.upper():=^40}', f'{'encerrando sistema'.upper():=^40}',f'{'='*40}')
OPTION_ADD, OPTION_DELETE, OPTION_DISPLAY, OPTION_CLOSE = ('[1] Adicionar', '[2] Deletar', '[3] Visualizar Compras', '[4] Fechar Programa')
while True:
    print(MENU_MAIN)
    print(OPTION_ADD)
    print(OPTION_DELETE)
    print(OPTION_DISPLAY)
    print(OPTION_CLOSE)
    print(LINE_MENU)
    escolha_user = input('Digite sua escolha: ').strip()
    os.system('cls')
    flag, numero = validacao_menu_main(escolha_user)

    if not flag: # Se escolha_user não tiver válido
        continue

    if numero == 1:
        while True:
            print(ADD_PRODUCT)
            new_product = input('Digite o nome do produto: ').strip().upper()

            if validador_new_product(new_product, lista_de_compra):
                print('Produto adicionado!')

            else:
                print('ERRO! Campo vazio.')
                continue
            print(LINE_MENU)
            input('Digite qualquer coisa para continuar....')
            os.system('cls')
            break
        continue
    elif numero == 2:
        print(DELETE_PRODUCT)
        if not lista_vazia(lista_de_compra):
            print('Lista vazia! Adicione algo.')
        else:
            os.system('cls')
            while True:
                print(DELETE_PRODUCT)

                view_list(lista_de_compra)

                del_product = input('\nDigite um item para excluir: ').strip().upper()

                flag_del, numdel = exclusao_item_list(del_product)
                if flag_del:
                    lista_de_compra.pop(numdel)
                    print('Produto removido!')
                    view_list(lista_de_compra)
                    break
                else:
                    continue

        print(LINE_MENU)
        input('Digite qualquer coisa para continuar....')
        os.system('cls')
        continue
    elif numero == 3:
        print(DISPLAY_PRODUCT)
        if not lista_vazia(lista_de_compra):
            print('Lista vazia! Adicione algo.')
        else:
            antes = 0
            for indice, produto in enumerate(lista_de_compra):
                linha = f'{indice} - {produto}'
                print(linha)
        print(LINE_MENU)
        input('Digite qualquer coisa para continuar....')
        os.system('cls')
        continue
    else:
        print(CLOSE_MENU)
        print('Obrigado por usar o sistema.')
        print(f'Número de produtos: {len(lista_de_compra)}')
        print(LINE_MENU)
        break

