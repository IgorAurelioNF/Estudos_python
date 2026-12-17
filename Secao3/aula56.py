"""
split e join com list e str
split - divide um string
join - une uma string
"""

frase = 'Olha só que, coisa interessante'

lista_palavras = frase.split() #Vai cortar aonde tem espaço, tranformando cada separação em um elemento
print(lista_palavras)

lista_frases_cruas = frase.split(',') # Vai cortar exatamento onde tem um vírgula
print(lista_frases_cruas)

lista_frases = []
for i, frase in enumerate(lista_frases_cruas):
    lista_frases.append(lista_frases_cruas[i].strip())

print('\n',lista_frases)





frase_unidas = '-'.join(lista_palavras) # Colocar a opção entre aspas entre os elementos
print(frase_unidas)