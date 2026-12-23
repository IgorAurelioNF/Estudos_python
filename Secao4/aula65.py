"""
Introdução às funções (def) em python. Funções são trechos de código usados para
replicar determinada ação ao longo do código. Elas podem receber valores para
parâmetros (argumentos) e retornar um valor específico. Por padrão, funções
Python retornam None (nada)
"""


def saudacao(nome= 'Sem Nome'):
    print(f'Olá, {nome}')

saudacao('Michelle')
saudacao('Ígor')
saudacao()