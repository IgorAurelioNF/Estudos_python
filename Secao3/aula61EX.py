"""
Calculo do primeiro dígito do CPF
CPF: 746.824.890-70
74682489070
Colete a soma dos 9 primeiros dígitos do CPF
multiplicando cada um dos valores por uma
contagem regressiva começando de 10

Ex.:  746.824.890-70 (746824890)
   10  9  8  7  6  5  4  3  2
*  7   4  6  8  2  4  8  9  0
   70  36 48 56 12 20 32 27 0

Somar todos os resultados: 
70+36+48+56+12+20+32+27+0 = 301
Multiplicar o resultado anterior por 10
301 * 10 = 3010
Obter o resto da divisão da conta anterior por 11
3010 % 11 = 7
Se o resultado anterior for maior que 9:
    resultado é 0
contrário disso:
    resultado é o valor da conta

O primeiro dígito do CPF é 7
"""

"""
Calculo do segundo dígito do CPF
CPF: 746.824.890-70
Colete a soma dos 9 primeiros dígitos do CPF,
MAIS O PRIMEIRO DIGITO,
multiplicando cada um dos valores por uma
contagem regressiva começando de 11

Ex.:  746.824.890-70 (7468248907)
   11 10  9  8  7  6  5  4  3  2
*  7   4  6  8  2  4  8  9  0  7 <-- PRIMEIRO DIGITO
   77 40 54 64 14 24 40 36  0 14

Somar todos os resultados:
77+40+54+64+14+24+40+36+0+14 = 363
Multiplicar o resultado anterior por 10
363 * 10 = 3630
Obter o resto da divisão da conta anterior por 11
3630 % 11 = 0
Se o resultado anterior for maior que 9:
    resultado é 0
contrário disso:
    resultado é o valor da conta

O segundo dígito do CPF é 0
"""
import re
import sys

import os #§
def limpar_tela():
    return os.system('cls')
 
def validador_entrada(cpf): #§ CampoVazio, ExclusaoDeLetrasCaracteresEspecias, NúmerosSequanciais, FatiamentoDeString
    if not cpf:#CampoVazio
        limpar_tela()
        print('!ERRO! Campo vazio.')
        return False, None

    cpf_enviado_user = re.sub(# Exclusao De Letras e Caracteres Especias
            r'[^0-9]',
            '',
            cpf)

    try:# NúmerosSequanciais?
        entrada_sequencial = cpf_enviado_user == cpf_enviado_user[0] * len(cpf_enviado_user)
        if entrada_sequencial:
            print('Você enviou números sequanciais!')
            sys.exit()
    except IndexError:# CampoVazio
        limpar_tela()
        print('!ERRO! Campo vazio.')
        return False, None

    numeros_cpf = cpf_enviado_user[:9]# FatiamentoDeString

    return True, numeros_cpf

def algoritimo_do_1_digito(lista_números_cpf):# Todo ALGORITMO ATÉ A ANTES A VALIDAÇÃO
    decrescente, soma_numeros = 10, 0
    for numeros in lista_números_cpf: #§ MULTIPLICANDO CADA NÚMERO
        multiplicacao = int(numeros) * decrescente
        soma_numeros += multiplicacao #§ SOMA DE CADA NÚMERO MULTIPLICADO
        decrescente -= 1

    multiplicado_por_10 = soma_numeros * 10 #§ MULTIPLICACAO DA SOMA

    resto_de_11 = multiplicado_por_10 % 11 #§ PEGANDOO RESTO DA DIVISÃO DA MULTIPLICACAO POR 11

    if resto_de_11 <= 9:
        return True, resto_de_11
    else:
        return False, 0

def algoritimo_do_2_digito(primeiro_digito, numeros_cpf):
    numeros_cpf += str(primeiro_digito)

    decrescente, soma_numeros = 11, 0
    for numero in numeros_cpf:
        multiplicacao = int(numero) * decrescente
        soma_numeros += multiplicacao
        decrescente -= 1

    multiplica_por_10 = soma_numeros * 10

    resto_de_11 = multiplica_por_10 % 11
    if resto_de_11 <= 9:
        return True, resto_de_11
    else:
        return False, 0









while True: 
    cpf_informado_user = input('Digite o CPF sem pontuação: ').strip()#.replace('.','').replace('-','')

    flag_entrada, cpf_para_validar = validador_entrada(cpf_informado_user)
    if not flag_entrada:
        continue

    validador1, numero_10 = algoritimo_do_1_digito(cpf_para_validar)

    validador2, numero_11 = algoritimo_do_2_digito(numero_10, cpf_para_validar)

    cpf =  f'{cpf_para_validar}{numero_10}{numero_11}'
    if validador1 and validador2:
        print(f'CPF válido: {cpf}')
    else:
        print('CPF Inválido!')