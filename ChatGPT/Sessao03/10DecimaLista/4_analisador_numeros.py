numeros = [12, 7, 20, 3, 15, 8, 24]



def contador_de_pares_impares(lista):
    pares, impares = 0, 0
    for numero in lista:
        if numero % 2 == 0:
            pares += 1
        else: 
            impares +=1
    return pares, impares

def somar_todos_elementos(lista):
    somar = 0
    for numero in lista:
        somar += numero
    return somar

def maior_numero_da_lista(lista):
    maior_numero = lista[0]
    for numero in lista:
        if numero > maior_numero:
            maior_numero = numero
    return maior_numero


def nova_lista_acimada_de_10(lista):
    new_lista = lista.copy()
    while True:
        flag_reset = False
        for indice, numero in enumerate(new_lista):
            if numero < 10:
                new_lista.pop(indice)
                flag_reset = True
                break
        if flag_reset:
            continue
        else:
            return new_lista

input('Aperte enter para verificar a lista: ')


print(f'Lista Original: {numeros}')

pares_end, impares_end = contador_de_pares_impares(numeros)
print(f'Pares: {pares_end}')
print(f'Ímpares: {impares_end}')

print(f'Soma de tdos elementos: {somar_todos_elementos(numeros)}')

print(f'Maior Número: {maior_numero_da_lista(numeros)}')

print(f'Lista Filtrada: {nova_lista_acimada_de_10(numeros)}')
