nomes = ['Ana', 'Carlos', 'Bruno']

nomes.append('Mariana')
nomes.insert(1, 'Pedro')
nomes.pop(2)

for i in range(len(nomes)):
    print(f'{i} - {nomes[i]}')

tamanho = len(nomes)
print(f'Total de nomes: {tamanho}')