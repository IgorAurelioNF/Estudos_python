import os
# MENU MAIN
SCREEN_MAIN, OPTION1, OPTION2, OPTION3, OPTION4, OPTION5, OPTION6, LINE_MENU =[f'{'LISTA DE COMPRAS':=^32}', f'Adicionar produtos',f'Exibir Produtos', f'Alterar produto',f'Remover produto', f'Limpar lista', f'Encerrar', f'{'='*32}']
# SCREEN OPTIONS
NEW_PRODUCT, DISPLAY_PRODUCT, ALTER_PRODUCT, REMOVE_PRODUCT, CLEAR_LIST, CLOSE= [f'{OPTION1.upper():=^32}', f'{OPTION2.upper():=^32}', f'{OPTION3.upper():=^32}', f'{OPTION4.upper():=^32}', f'{OPTION5.upper():=^32}', f'{OPTION6.upper():=^32}']

product_list = []
indice_lista = 0

while True:
    # MENU PRINCIPAL
    print(f'{SCREEN_MAIN} \n[1] {OPTION1} \n[2] {OPTION2} \n[3] {OPTION3} \n[4] {OPTION4} \n[5] {OPTION5} \n[6] {OPTION6} \n{LINE_MENU}')
    choice_user = input('Digite a opição: ')

    # VALIDADOR DE OPÇÃO {None, int, !negativo, limit}
    if not choice_user: # {None}
        os.system('cls')
        print('ANTENÇÃO: Campo de opção vazia!')
        continue

    try: #{int}
        option_user = int(choice_user)
    except ValueError:
        os.system('cls')
        print('ATENÇÃO: Opição inválida, digite apenas de 1 a 5.')
        continue

    if option_user == 0: # {!negativo, limit}}
        os.system('cls')
        print('ATENÇÃO: Não tem a opção 0')
        continue
    elif option_user < 0:
        os.system('cls')
        print('ATENÇÃO: Não tem opção negativa.')
        continue
    elif option_user > 6:
        os.system('cls')
        print('ATENÇÃO: Não tem opção maior que 6.')
        continue

    os.system('cls')
    if option_user == 1:
        while True:
            print(NEW_PRODUCT)
            new_product = input('Digite o novo produto: ').strip()

            if not new_product: # VALIDADOR DE CAMPO VAZIO
                os.system('cls')
                print('ATENÇÃO: Campo novo produto vazio.')
                continue

            product_list.append(new_product)
            print(f'{indice_lista} - {product_list[indice_lista]}')
            indice_lista += 1
            print(LINE_MENU)
            input('Digite em qualquer tecla para sair...')
            os.system('cls')
            break
        continue
    elif option_user == 2: # VISUALIZAR TABELA
        print(DISPLAY_PRODUCT)
        if not product_list:
            print('Lista vazia. Adicione produtos para manipula-la.')
        else:
            for i in range(len(product_list)):
                print(f'{i}-{product_list[i].upper()}')
        print(LINE_MENU)
        input('Digite em qualquer tecla para sair...')
        os.system('cls')
        continue
    elif option_user == 3: # ALTERAR PRODUTO
        print(ALTER_PRODUCT)
        if len(product_list) == 0:
            print('Lista vazio, não tem como alterar produtos.')
        else:
            print(f'{'Tabela de Produtos'.upper():-^32}')
            for i_alter in range(len(product_list)): # EXIBIR PARA O USUÁRIO
                print(f'{i_alter}-{product_list[i_alter].upper()}')
                registered_products = i_alter
            while True:
                while True:
                    print(f'{'-'*32}')
                    num_produto = input('Digite número do produto para alterar: ').strip()

                    if not num_produto:
                        print(f'{'-'*32}')
                        print('ATENÇÃO: Campo alterar produto vazio.')
                        continue

                    try:
                        num_produto_int = int(num_produto)
                    except ValueError:
                        print(f'{'-'*32}')
                        print('ATENÇÃO: Digite apenas o número.')
                        continue

                    if not 0 <= num_produto_int <= registered_products:
                        print(f'{'-'*32}')
                        print('ATENÇÃO: Não tem essa opção na tabela.')
                        continue

                    while True:
                        alter_value = input('Digite o nome do Produto: ')
                        if not alter_value:
                            print(f'{'-'*32}')
                            print('ATENÇÃO: Campo vazio, tente novamente.')
                            continue
                        break
                    product_list[num_produto_int] = alter_value 
                    
                    print(f'{num_produto_int} - {product_list[num_produto_int]}')
                    break
                break
        print(LINE_MENU)
        input('Digite em qualquer tecla para sair...')
        os.system('cls')
        continue
    elif option_user == 4: # REMOVER PRODUTO
        if len(product_list) == 0:
                print('Lista vazio, não tem como remover produtos.')
        else:
            print(REMOVE_PRODUCT)
            print(f'{'Tabela de Produtos'.upper():-^32}')
            for i_remove in range(len(product_list)): # EXIBIR PARA O USUÁRIO
                print(f'{i_remove}-{product_list[i_remove].upper()}')
                registered_products_remove = i_remove
            print(f'{'-'*32}')
            while True:
                num_produto_remove = input('Digite número do produto para remover: ')
                if not num_produto_remove:
                    print(f'{'-'*32}')
                    print('ATENÇÃO: Campo remover produto vazio.')
                    continue

                try:
                    num_produto_remove_int = int(num_produto_remove)
                except ValueError:
                    print(f'{'-'*32}')
                    print('ATENÇÃO: Digite apenas o número.')
                    continue

                if not 0 <= num_produto_remove_int <= registered_products_remove:
                    print(f'{'-'*32}')
                    print('ATENÇÃO: Não tem essa opção na tabela.')
                    continue

                product_list.pop(num_produto_remove_int)
                indice_lista -=1
                print('Produto Removido!')
                print(LINE_MENU)
                input('Digite em qualquer tecla para sair...')
                os.system('cls')
                break
            continue
    elif option_user == 5:
        print(CLEAR_LIST)
        product_list.clear()
        indice_lista = 0
        print('Lista limpa. Adicione produtos para manipula-la.')
        print(LINE_MENU)
        input('Digite em qualquer tecla para sair...')
        os.system('cls')
        continue
    elif option_user == 6:
        print(CLOSE)
        print('Obrigado por usar o programa.')
        print(LINE_MENU)
        break