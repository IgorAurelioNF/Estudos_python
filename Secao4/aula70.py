"""
Retorno de valores das funções (return)
"""

def soma(x, y):
    if x > 10:
        return 'X é maior que 10'
    return x + y

soma1 = soma(2, 2)
soma2 = soma(3, 3)
print(f'{soma1} + {soma2} = {soma1+soma2}')

print(soma(11, 55))