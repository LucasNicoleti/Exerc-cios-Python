f = str(input('Digite uma frase: ')).upper().strip()
print('''A letra "A" aparece {} vezes na frase.
A Primeira letra "A" aparece na posição {}.
A Ultima letra "A" apareceu na posição {}'''.format(f.count('A'), f.find('A')+1, f.rfind('A')+1))

