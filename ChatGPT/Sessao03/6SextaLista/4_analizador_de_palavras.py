"""
Crie um programa que solicite uma palavra e apresente as seguintes informações:
- A palavra original e a palavra invertida.
- A quantidade total de caracteres.
- Quantas vogais (a, e, i, o, u) existem, ignorando diferenças entre maiúsculas e minúsculas.
- Quantas vezes aparece a letra a.
- Se a palavra é um palíndromo.
Para esta atividade, considere palavras sem acentos e sem espaços.
"""
import os

vowels_cont = 0
cont_a = 0
while True:
    word_user = input('Digite uma palavra para analizarmos ela: ')
    word_user = word_user.strip().lower()

    if not word_user:
        print('!ERRO!Digite uma palvra.TENTE NOVAMENTE.')
        continue

    total_character = len(word_user)# TAMANHO DA PALAVRA

    word_inverted = word_user[total_character::-1]# PALAVRA INVERTIDA

    for letter in word_user: # CONFERIR VOGAIS
        if letter in "aeiou":
            vowels_cont += 1

    #cont_a = word_user.count('a') # count a
    for letter in word_user:
        if letter == 'a':
            cont_a +=1
    if word_user == word_inverted:
        palindromo = f'SIM.'
    else: 
        palindromo = f'NÃO.'

    print('='*40)
    print(f'Palavra Normal: {word_user.title()}')
    print(f'\tPalavra Invertida: {word_inverted.title()}')
    print(f'\tNúmero Total de caracteres: {total_character}')
    print(f'\tQuantidade de vogais: {vowels_cont}')
    print(f'\tNúmero total de a e A: {cont_a}')
    print(f'\tA palavra é um palíndromo: {palindromo}')

    resetar = input('\nQuer tentar novamente? [s]im [n]ão? \nDigite: ')
    resetar = resetar.strip().lower().startswith('s')
    if resetar:
        vowels_cont = 0
        cont_a = 0
        os.system('cls')
        continue
    else:
        print(f'\nAdeus!')
        break
