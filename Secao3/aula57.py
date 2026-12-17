"""
Lista de lista e seus índices
"""

salas = [
    #0             1
    ['Michelle', 'Ianny'], #0
    #0
    ['Igor',], #1
    #0             1         2    3  0  1   2   3   4
    ['Mariléa', 'Fabiano', 'Liz', (  0, 10, 20, 30, 40)],#2
]

print(salas[0] [1])


print(salas[2] [3] [2])







lista_numeros = []
for sala in salas: #Salas (elemento da lista)
    for aluno in sala:# nome aluno (elementos as listas internos)
        for num in aluno: #"desmenbrando" os alunos e procurando os números
            if sala == salas[2] and aluno == salas[2] [3]:
                lista_numeros.append(str(num))

numeros = '-'.join((lista_numeros))
print(numeros)