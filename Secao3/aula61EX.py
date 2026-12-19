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
import os #§
def limpar_tela():
    return os.system('cls')
 
def validador_cpf(cpf):
    numeros_str = []
    num_int = 0
    if not cpf:
        limpar_tela()
        print('!ERRO! Canpo vazio.')
        return False, None

    for indice in cpf: #§
        try:
            num_int = int(indice)
            numeros_str.append(num_int)
        except ValueError:
            limpar_tela()
            print('Digite apenas números!')
            return False, None
    return True, numeros_str

def algoritimo_cpf(lista_números_cpf):# Todo ALGORITMO ATÉ A ANTES A VALIDAÇÃO
    decrescente = 10
    lista_multiplicados = []
    for numeros in lista_números_cpf: #§ MULTIPLICANDO CADA NÚMERO
        multiplicacao = numeros * decrescente
        lista_multiplicados.append(multiplicacao)
        decrescente -= 1

    soma_numeros = 0
    for numeros in lista_multiplicados: #§ SOMA DE TODOS OS 9 DIGITOS
        soma_numeros += numeros

    multiplicado_por_10 = soma_numeros * 10 #§ MULTIPLICACAO DA SOMA

    comparacao_para_validar = multiplicado_por_10 % 11 #§ PEGANDOO RESTO DA DIVISÃO DA MULTIPLICACAO POR 11
    return comparacao_para_validar










while True: 
    cpf_user = input('Digite os 9 primeiros digitos do seu CPF, sem pontuação: ')

    flag_numeros, numeros_listados = validador_cpf(cpf_user) # FLAG + SEPARARAÇÃO E CONVERSÃO DOS NÚMEROS
    if not flag_numeros:
        continue

    validador =algoritimo_cpf(numeros_listados)

    print(f'Primeiro digito do cpf é {validador}.' if validador <= 9 else f'CPF inválido, não bate com o algorismo.')

    fechar_programa = input('Deseja fechar o programa? [s]im ou [n]ao? ').strip().startswith('s')
    if fechar_programa:
        print('Obrigado por usar o programa!')
        break
    else:
        limpar_tela()
        continue

