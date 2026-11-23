import os
summary = f'{'DESPESAS:'}'
cont_expense = 0
expense_sum = 0
value_expense = 0
name_expense = ''
while True:
    print(f'{'CONTROLE DE GASTOS':=^40}')
    print(f'[1] Registrar uma despesa')
    print(f'[2] Consultar resumo')
    print(f'[3] Encerrar')
    print(f'{'='*40}')
    user_choice = input('Digite a opção: ').strip()

    if not user_choice:
        print('!ERRO!Escolha algo para esolher.')
        continue
    
    user_choice = user_choice[0]
    if user_choice == '1':
        os.system('cls')
        print(f'{'REGISTRO DE DESPESA':=^40}')
        while True:
            name_expense = input('-Nome da despesa: ').strip().title()

            if not name_expense: # VALIDADOR CAMPO VAZIO
                print('!ERRO!Campo "nome da despesa" vazio. TENTE NOVAMENTE.')
                continue
            break
        while True:
            value_expense = input('-Valor da despesa: R$').strip()
            
            if not value_expense:
                print('!ERRO! Campo "Valor da despesa" vazio. TENTE NOVAMENTE.')
                continue

            try: # VALIDADOR PARA FLOAT
                value_expense = float(value_expense)
            except ValueError:
                print(f'Valor inválido. TENTE NOVAMENTE.')
                continue

            if (value_expense < 0): # VALIDADOR DE NÚMERO NEGATIVO E NULO
                print(f'!ERRO! Não pode número NEGATIVO. TENTE NOVAMENTE.')
                continue
            elif value_expense == 0:
                print(f'!ERRO! Não pode númer ZERO. TENTE NOVAMENTE.')
                continue
            else: # ARMAZEM DE DESPESAS
                cont_expense += 1
                expense_sum += value_expense
                summary += f'\n\t{cont_expense}-{name_expense} = {value_expense}'
                print('='*40)
                print('\n')
                break
        continue # VOLTA PARA O WHILE MAIN

    elif user_choice == '2':
        os.system('cls')
        if  cont_expense == 0: # CÁLCULO MÉDIA
            message_average ='Nenhuma Despesa para fazer média'
        else:
            average_expense = expense_sum / cont_expense
            message_average = f'Média por despesa: R${average_expense:.2f}'
        print(f'{'CONSULTA RESUMO':=^40}')
        print(summary)
        print('-'*40)
        print(f'Total Gasto: R${expense_sum:.2f}')
        print(f'Total de despesas: {cont_expense}')
        print(message_average)
        print('='*40)
        print('\n')
        continue

    elif user_choice == '3':
        os.system('cls')
        print('Adeus, obrigado por usar o programa.')
        break
    else:
        os.system('cls')
        print('Opção inválida. TENTE NOVAMENTE.')
        continue
print(f'{'DADOS INFORMADOS:':=^40}')
if  cont_expense == 0: # CÁLCULO MÉDIA
    message_average ='Nenhuma Despesa para fazer média'
else:
    average_expense = expense_sum / cont_expense
    message_average = f'Média por despesa: R${average_expense:.2f}'
print(summary)
print('-'*40)
print(f'Total Gasto: R${expense_sum:.2f}')
print(f'Total de despesas: {cont_expense}')
print(message_average)
print('='*40)


