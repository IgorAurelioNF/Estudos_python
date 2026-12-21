import random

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
    nove_digitos = ''
    for i in range(9):
        nove_digitos += str(random.randint(0,9))

    validador1, numero_10 = algoritimo_do_1_digito(nove_digitos)

    validador2, numero_11 = algoritimo_do_2_digito(numero_10, nove_digitos)

    cpf =  f'{nove_digitos}{numero_10}{numero_11}'
    if validador1 and validador2:
        print(f'CPF válido: {cpf}')
        break


#GERADOR DE 1MILHÃO DE CPF's
# for i in range(1000000):
#     nove_digitos = ''
#     for i in range(9):
#         nove_digitos += str(random.randint(0,9))

#     validador1, numero_10 = algoritimo_do_1_digito(nove_digitos)

#     validador2, numero_11 = algoritimo_do_2_digito(numero_10, nove_digitos)

#     cpf =  f'{nove_digitos}{numero_10}{numero_11}'
#     if validador1 and validador2:
#         print(f'CPF válido: {cpf}')