"""
Introdução ao desempacotamento
"""

nomes = ['Michelle', 'Ígor', 'Ianny', 'Fabiano']
nome1, nome2, nome3, nome4 = nomes
# MESMA COISA QUE -> nome1, nome2, nome3, nome4 = ['Michelle', 'Ígor', 'Ianny', 'Fabiano']

nome5, *_ = ['Victor', 'Nilde', 'Levi', 'Liz'] 

print(nome1)

print(f'Nome do Pai: {nome5} e o resto: {_}')