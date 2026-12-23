"""
Argumentos nomeados e não nomeados em funções Python
Argumentos nomeado tem nome com sinal de igual
Argumento não nomeado recebe apenas o argumento (valor)
"""

def soma(x, y, z):
    print(f'{x=} {y=} {z=} | x + y + z = {x + y + z}')

soma(1, 2, 3)

soma( 1, z=3, y=2)