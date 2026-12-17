# Desempacotamento em chamadas
# de métodos e funções

string = 'ABCD'
lista = ['Michelle', 'Igor', 1, 2, 3, 4, 'Luke']
tupla = 'Python', 'é' 'legal'
salas = [
    ['Michelle', 'Ianny'],
    ['Igor',],
    ['Mariléa', 'Fabiano', 'Liz',],]




a, b, *_, c = lista
print(a, c)     # Imprimindo o primeiro e último elemento


print(*lista)    # Imprime a lista sem apas e parenteses, serve com string, lista e tupla



print(*salas, sep='\n') # mostra mais "organizada" as listas dentro de listas