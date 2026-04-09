a=int(input('DIgite em que ano estamos: '))
if a % 4 == 0 and a % 100 != 0 or a % 400 == 0:
    print('O ano de {}, É BISSEXTO!'.format(a))
else:
    print('O ano de {}, NÃO É BISSEXTO!'.format(a))