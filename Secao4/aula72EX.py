# Exercícios com funções

# Crie uma função que multiplica todos os argumentos
# não nomeados recebidos
# Retorne o total para uma variável e mostre o valor
# da variável.
def multiplicacao(*args):
    multiplica = 1
    for numeros in args:
        multiplica *= numeros
    return multiplica

numeros = 10, 1, 10, 1, 1, 1,
resultado = multiplicacao(*numeros)
print(resultado)

# Crie uma função fala se um número é par ou ímpar.
# Retorne se o número é par ou ímpar.

def impar_par(numero):
    # if numero % 2 == 0:
    #     return f'{numero} é par.'
    # return f'{numero} é ímpar.'
    return f'{numero} é par.' if numero % 2 == 0 else f'{numero} é ímpar.'
numero_user = int(input('Digite um número: '))

print(impar_par(numero_user))