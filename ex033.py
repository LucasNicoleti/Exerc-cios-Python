n1 = int(input('Digite o Primeiro Valor: '))
n2 = int(input('Digite o Segundo Valor: '))
n3 = int(input('Digite o Terceiro Valor: '))
if n1 > n2 and n1 > n3:
    MAIOR = n1
if n2 > n1 and n2 > n3:
    MAIOR = n2
if n3 > n1 and n3 > n2:
    MAIOR = n3
if n1 < n2 and n1 < n3:
    MENOR = n1
if n2 < n1 and n2 < n3:
    MENOR = n2
if n3 < n1 and n3 < n2:
    MENOR = n3

print('O maior valor digitado foi: {} e o menor foi: {}'.format(MAIOR, MENOR))
