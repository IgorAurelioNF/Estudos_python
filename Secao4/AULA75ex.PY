# Exercícios
# Crie funções que duplicam, triplicam e quadruplicam
# o número recebido como parâmetro
import os
import re

def limpa_tela():
    return os.system('cls')

def validador_entrada(numero):
    numero = re.sub(r'[^0-9]','',numero)

    if not numero:
        limpa_tela()
        print('Campo Vazio!')
        return False, None
    numero = int(numero)
    return True, numero

def operacoes(numero):
    numeros_calculados = []
    def quadruplicar(numero):
        quatro_vezes = numero * 4
        def triplicar(numero):
            tres_vezes = numero * 3
            def duplicar(numero):
                duas_vezes = numero * 2
                return numeros_calculados.append(duas_vezes)
            duplicar(numero)
            return numeros_calculados.append(tres_vezes)
        triplicar(numero)
        return numeros_calculados.append(quatro_vezes)
    quadruplicar(numero)
    return numeros_calculados






while True:
    numero_user = input('Digite um número: ').strip()
    flag_validador, numero = validador_entrada(numero_user)

    if not flag_validador:
        continue

    numero_calculado = operacoes(numero)
    for i in range(1):
        print(f'Duplicado: {numero_calculado[0]}')
        print(f'Triplicado: {numero_calculado[1]}')
        print(f'Quaduplicado: {numero_calculado[2]}')
    break