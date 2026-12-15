import os
LINE_MENU = '='*30
nomes_fila = []
atendida = 0

def limpa_tela():
    os.system('cls')

def menu_line():
    print(f'{'fila'.upper():=^30}')
    print('[1] Adicionar pessoa')
    print('[2] Atender próxima pessoa')
    print('[3] Consultar fila')
    print('[4] Consultar estatística')
    print('[5] Encerrar')
    print('='*30)

def validador_opcao(opcao):
    if not opcao:
        os.system('cls')
        print('Erro! Campo vazio!')
        return False

    try:
        numero = int(opcao)
    except ValueError:
        os.system('cls')
        print('Error! Opção inválida')
        return False

    if  not 1<= numero <= 5:
        os.system('cls')
        print('Erro! Não tem essa opção')
        return False

    return numero

def validador_nome(nome):
    if not nome:
        limpa_tela()
        print('Erro! Campo Vazio!')
        return False
    return True


def consultar_fila(lista):
    for indice, nome in enumerate(lista, start=1):
        print(f'{indice} - {nome}')


while True:
    menu_line()

    choice_user = input('Digite a opção: ')
    opcao = validador_opcao(choice_user)

    if not opcao:
        continue
    limpa_tela()

    if opcao == 1:
        while True:
            print(f'{'adicionar'.upper():=^30}')
            add_people = input('Digite o nome da pessoa: ').strip().title()

            if not validador_nome(add_people):
                continue

            nomes_fila.append( add_people)
            print('Nome adicionado.')
            print(LINE_MENU)
            input('Aperte enter para voltar ao menu...')
            limpa_tela()
            break
        continue
    elif opcao == 2:
        print(f'{'Próximo da Fila'.upper():=^30}')
        if not nomes_fila:
            print('Não tem ningém na fila.')
        else:
            cliente = nomes_fila.pop(0)
            print(f'Nome: {cliente}')
            atendida += 1
        print(LINE_MENU)
        input('Aperte enter para voltar ao menu...')
        limpa_tela()
        continue
    elif opcao == 3:
        print(f'{'Consulta a Fila'.upper():=^30}')
        if not nomes_fila:
            print('Fila vazia')
        else:
            consultar_fila(nomes_fila)
        print(LINE_MENU)
        input('Aperte enter para voltar ao menu...')
        limpa_tela()
        continue
    elif opcao == 4:
        print(f'{'Estatística'.upper():=^30}')
        print(f'Número de pessoas atendidas: {atendida}')
        print(f'Pessoas não atendidas: {len(nomes_fila)}')
        print(LINE_MENU)
        input('Aperte enter para voltar ao menu...')
        limpa_tela()
        continue
    elif opcao == 5:
        print(f'{'Programa encerrado'.upper():=^30}')
        print(f'Número de pessoas atendidas: {atendida}')
        print(LINE_MENU)
        break
    else:
        print('ERRO! Não era pra chegar aqui!')
        continue
