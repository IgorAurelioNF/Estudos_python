"""
enumerate - enumera iteráveis (índice)
"""

lista = ['Michelle', 'Igor','Ianny']
lista.append('Fabiano')

lista_enumerada = enumerate(lista)

print(lista_enumerada) # mostrando aonde foi armazenado o objeto

for item in lista_enumerada: # Mostrando por índice ele é consumível
    print(item)

print('\nenumerate sem limite:')
for item in enumerate(lista): # Forma de contornar o limite
    print(item)

for item in enumerate(lista): 
    print(item)



lista_enumerada_2 = list(enumerate(lista, start=1)) # armazenando o enumerate em uma lista e começando a contar por 1
print(f'\nLista enumerada arquivada em uma lista: {lista_enumerada_2}') # tuplas dentro da lista

print('\nImprimindo apenas os números e nomes com desempacotamento')
for item in enumerate(lista, start=1):
    indice, nome = item
    print(indice,nome)

print('\nDesempacotamento no for: ')
for i,n in enumerate(lista, start=1):
    print(i, n)

print('\nDois for para imprimir o valor sem os parênteses e aspas:')
for tupla_enumerada in enumerate(lista, start=1): #Vai pegar os valores
    print('FOR da tupla:')
    for valor in tupla_enumerada: #Imprimir os valores sem syntaxe da tupla
        print(f'\t{valor}')

print(f'\nUtilizando o índice para puxar o índice de uma lista: ')
for indice, nome in enumerate(lista):
    print(indice, lista[indice])