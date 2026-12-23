"""
Higher Order Functions
Funções de primeira classe
"""
def saudacao(msg, nome):
    return f'{msg}, {nome}'

def executar(funcao, *args):
    return funcao(*args)

texto = executar(saudacao, 'Bom dia', 'Michelle')

menssagem = texto
print(menssagem)

frase = executar
menssagem_2 = frase(saudacao, 'Boa Noite', 'Ígor')
print(menssagem_2)