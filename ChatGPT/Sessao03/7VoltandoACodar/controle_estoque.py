import os
#MENU
FIRST_PRODUCT_MENU = f'{'PRIMEIRO PRODUTO':=^29}'
STOCK_MENU = f'{'ESTOQUE':=^29}'
LINE_MENU = f'='*29
#OPÇÕES
CHECK_STOCK = '[1]-Consultar Estoque'
ADD_UNITS = '[2]-Adicionar Unidades'
REMOVE_UNITS = '[3]-Retirar Unidades'
ANALYZE_INVENTORY = '[4]-Analisar Estoque'
CLOSE = '[5]-Encerrar'
#TELAS
INVENTORY = f'{'ESTOQUE':=^29}'
NEW_UNITS = f'{'ADICIONAR UNIDADE':=^29}'
DOWM_UNITS = f'{'RETIRAR UNIDADES':=^29}'
VIEW_STATISTIC = f'{'ANÁLISE DO ESTOQUE':=^29}'
CLOSE_SYSTEM = f'{'TELA FINAL':=^29}'

produto = ''
qtd_produto = ''
escolha = ''
identified = None
pairs = 0
odd_numbers = 0
soma = 0
flag_inventory_0 = None

while True: # PRIMEIRO PRODUTO CADASTRADO
    while True:
        identified = False  
        print(FIRST_PRODUCT_MENU)
        produto = input('Digite o primeiro produto: ').strip().upper()

        if not produto:
            os.system('cls')
            print('Campo vazio. TENTE NOVAMENTE.')
            continue
        
        for num in range(10): # VERIFICADOR DE PRESENÇA DE NÚMEROS NO PRODUTO
            if str(num) in produto:
                identified = True
                break

        if identified: # RESET
            os.system('cls')
            print('Não pode haver números no nome do produto. TENTE NOVAMENTE.')
            continue
        break
    while True:
        qtd_produto = input('Digite a Quantidade: ')

        try: # VERIFICADOR DE NÚMERO INTEIRO
            qtd_produto_conversao = int(qtd_produto)
        except ValueError:
            os.system('cls')
            print('Digite um número inteiro. TENTE NOVAMENTE.')
            print(FIRST_PRODUCT_MENU)
            print(f'Produto Cadastro: {produto}')
            continue

        if qtd_produto_conversao < 0:
            os.system('cls')
            print('Número negativo, cadastro negado. TENTE NOVAMENTE.')
            print(FIRST_PRODUCT_MENU)
            print(f'Produto Cadastro: {produto}')
            continue
        break


    print(LINE_MENU)


    break

while True:
    print(STOCK_MENU)
    print(CHECK_STOCK)
    print(ADD_UNITS)
    print(REMOVE_UNITS)
    print(ANALYZE_INVENTORY)
    print(CLOSE)
    print(LINE_MENU)
    escolha = input('Escolha uma opção: ')

    try: # VALIDADOR DE CONVERSOR
        escolha_conversao = int(escolha)
    except ValueError:
        os.system('cls')
        print('Não é um inteiro. TENTE NOVAMENTE.')
        continue

    if not 1 <= escolha_conversao <= 5: # VALIDADOR DE OPÇÃO
        os.system('cls')
        print('Não tem essa opção. TENTE NOVAMENTE')
        continue

    os.system('cls')

    if escolha_conversao == 1:
        print(INVENTORY)
        print(f'{produto} ---- {qtd_produto_conversao} UN')
        print(LINE_MENU)
        input('Pressione Enter para voltar...')
        os.system('cls')
        continue
    elif escolha_conversao == 2:
        while True:
            print(NEW_UNITS)
            add_unidades = input('Digite a quantidade: ')

            try: # VALIDADOR DE INTEIRO
                add_unidades_conversao = int(add_unidades)
            except:
                os.system('cls')
                print('Digite um inteiro. TENTE NOVAMENTE.')
                continue

            if add_unidades_conversao <= 0: # VARIFICADOR DE NÚMERO NEGATIVO
                os.system('cls')
                print('Não pode adicionar número negativo. TENTE NOVAMENTE.')
                continue

            print(LINE_MENU)
            qtd_produto_conversao += add_unidades_conversao # ADIÇÃO DAS UNIDADES
            print('Quantidade atualizada.')

            input('Pressione Enter para voltar...')
            os.system('cls')
            break
        continue
    elif escolha_conversao == 3:
        while True:
            print(DOWM_UNITS)
            dowm_units = input('Digite a quantidade: ')

            try: # VALIDADOR DE INTEIRO
                dowm_units_conversao = int(dowm_units)
            except:
                os.system('cls')
                print('Digite um inteiro. TENTE NOVAMENTE.')
                continue

            if dowm_units_conversao <= 0: # VALIDADOR SE O NÚMERO É NEGATIVO
                os.system('cls')
                print('Não pode ser número negativo. TENTE NOVAMENTE.')
                continue
            if dowm_units_conversao > qtd_produto_conversao: # VALIDADOR SE O NÚMERO É MENOR QUE O DO ESTOQUE
                os.system('cls')
                print(f'Valor acima do estoque. TENTE NOVAMENTE.')
                continue
            print(LINE_MENU)

            qtd_produto_conversao -= dowm_units_conversao # REMOÇÃO DAS UNIDADES
            print('Quantidade reduzida.')

            input('Pressione Enter para voltar...')
            os.system('cls')
            break
        continue
    elif escolha_conversao == 4:
        while True:
            print(VIEW_STATISTIC)
            for unidade in range(1,qtd_produto_conversao+1): # ALGORITMO
                if unidade % 2 == 0:
                    pairs += 1
                else: 
                    odd_numbers += 1
                soma += unidade
                flag_inventory_0 = True

            if not flag_inventory_0:
                print('Estoque ZERADO, sem estoque para analisar.')
            else:
                print(f'Quantidade de pares: {pairs}')
                print(f'Quantidade de ímpares: {odd_numbers}')
                print(f'Soma dos Números: {soma}')
            print(LINE_MENU)
            input('Pressione Enter para voltar...')
            pairs = 0
            odd_numbers = 0
            soma = 0
            flag_inventory_0 = False
            os.system('cls')
            break
        continue
    else:
        print(CLOSE_SYSTEM)
        print(f'{produto} ---- {qtd_produto_conversao} UN')
        print('Obrigado por usar nosso sistema!')
        print(LINE_MENU)
        break