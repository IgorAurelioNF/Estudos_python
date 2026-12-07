import os

# MENU
MAIN_MENU = f'{'ESTACIONAMENTO':=^28}'
LINE_MENU = f'{'='*28}'
OPTION1 = f'[1] Registrar entrada'
OPTION2 = f'[2] Registrar saída'
OPTION3 = f'[3] Consultar estacionamento'
OPTION4 = f'[4] Relatório financeiro'
OPTION5 = f'[5] Encerrar'

# TELA
ENTRY = f'{'REGISTRO DE ENTRADA':=^28}'
EXIT = f'{'REGISTRO DE SAÍDA':=^28}'
CONSULTATION = f'{'CONSULTA':=^28}'
REPORT = f'{'RELATÓRIO FINANCEIRO':=^28}'
CLOSE = f'{'ENCERRAR':=^28}'

placa_carro = ''
vaga_ocupada = False
carros_atendidos = 0
faturamento = 0
valor_medio = 0

while True:
    print(MAIN_MENU)
    print(OPTION1)
    print(OPTION2)
    print(OPTION3)
    print(OPTION4)
    print(OPTION5)
    print(LINE_MENU)
    escolha = input('Digite a opção: ')

    if not escolha: # VALIDOR DE CAMPO VAZIO
        os.system('cls')
        print('!ERROR! Campo Vazio. TENTE NOVAMENTE.')
        continue

    try: # VALIDADOR DE CONVERSÃO
        escolha_int = int(escolha)
    except ValueError:
        os.system('cls')
        print('!ERROR! Digite apenas número. TENTE NOVAMENTE.')
        continue

    if not 1 <= escolha_int <= 5:
        os.system('cls')
        print('Opção Inválida.')
        continue
    os.system('cls')
    if escolha_int == 1:
        while True:
            print(ENTRY)
            if vaga_ocupada:
                print('Vaga Ocupada!')
            else:
                placa_carro = input('Digite a placa do carro: ').strip().upper()

                if not placa_carro:
                    os.system('cls')
                    print('!ERROR! Campo vazio. TENTE NOVAMENTE.')
                    continue
                print(LINE_MENU)
                vaga_ocupada = True
            input('Digite qualquer coisa para sair...')
            os.system('cls')
            break
        continue
    if escolha_int == 2:
        if not vaga_ocupada:
            print('Não existe veículo estacionado!')
            continue
        while True:
            print(EXIT)
            qtd_hora = input('Informe a quantidade de horas: ')

            if not qtd_hora:
                os.system('cls')
                print('!ERROR! Campo vazio. TENTE NOVAMENTE.')
                continue

            try:
                qtd_hora_int = int(qtd_hora)
            except ValueError:
                os.system('cls')
                print('Digite apenas números inteiros.')
                continue

            if qtd_hora_int <=0:
                os.system('cls')
                print('!ERRO! Não pode número nulo ou negativo.')
                continue
            print(LINE_MENU)
            if qtd_hora_int == 1:
                valor_estacionamento = 8.00
            else:
                valor_estacionamento = ((qtd_hora_int-1)*5) + 8.00
            
            print(f'Permanência {qtd_hora_int}: R${valor_estacionamento:.2f}')
            placa_carro = ''
            vaga_ocupada = False
            carros_atendidos += 1
            faturamento += valor_estacionamento
            input('Digite qualquer coisa para sair...')
            os.system('cls')
            break
        continue
    if escolha_int == 3:
        while True:
            print(CONSULTATION)
            if vaga_ocupada:
                print(f'Vaga ocupada: {placa_carro}')
            else:
                print(f'Vaga livre.')
            print(LINE_MENU)
            input('Digite qualquer coisa para sair...')
            os.system('cls')
            break
        continue
    if escolha_int == 4:
        print(REPORT)
        if valor_medio == 0:
            print('Nenhum carro atendido ainda.')
            print(LINE_MENU)
            input('Digite qualquer coisa para sair...')
            os.system('cls')
            continue
        valor_medio = faturamento / carros_atendidos
        print(f'Carros atendidos: {carros_atendidos}')
        print(f'Faturamento Total: R${faturamento:.2f}')
        print(f'Valor médio: {valor_medio}')
        print(LINE_MENU)
        input('Digite qualquer coisa para sair...')
        os.system('cls')
        continue
    if escolha_int == 5:
        print(CLOSE)
        print(f'Faturamento Total: R${faturamento:.2f}')

        if vaga_ocupada:
            print('AVISO. Tem carro na vaga.')

        print('Obrigado por usar o sitema!')
        print(LINE_MENU)
        break
