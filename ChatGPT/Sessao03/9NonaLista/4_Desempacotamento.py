alunos = ['Igor', 'Michelle', 'Lucas', 'Pedro', 'Ana']

aluno1, *_ = alunos

print(f'Primeiro Aluno: {aluno1}')
print(f'Demais Alunos: {_}')