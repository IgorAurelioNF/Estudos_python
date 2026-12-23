"""
args - Agumentos não nomeados
* - *args (empacotamento e desempacotamento)
"""
# Lembre-te de desempacotamento
# x, y, *resto = 1, 2, 3, 4
# print(x, y, resto)

#Aula 112
def soma(*args):
    soma = 0
    for numeros in args:
        soma += numeros
    print(args)
    return soma

soma_os_6 = soma(1, 2, 3, 4, 5, 6)
print('\nEmpacotando E Desempacotando com *args:')
print(soma_os_6)


#Aula 113
print('\n\nDesempacotando Variável no *args: ')
numeros = 1, 2, 3, 4, 5, 6, 7, 8, 9, 10
outra_soma = soma(*numeros)
print(outra_soma)


print('\n\nFunção sum():')
print(sum(numeros))