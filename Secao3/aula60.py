"""
Operação ternária (condicional de uma linha)
<valor> if <condicao> else <outro valor>
"""

condicao = 10 == 10
variavel = 'Verdadeiro' if condicao else 'Falso'

print(variavel)



digito = 9
novo_digito = digito if digito <= 9 else 0

print(novo_digito)



print('Valor' if True else 'Outro valor' if True else 'Fim')