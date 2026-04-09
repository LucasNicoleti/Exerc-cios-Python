a = float(input('Digite o comprimento da Primeira reta: '))
b = float(input('Digite o comprimento da Segunda reta: '))
c = float(input('Digite o comprimento da Terceira reta: '))
if a + b > c and a + c > b and b + c > a:
    print('Com essas 3 Retas é Possivel fazer um Triangulo!')
else:
    print('Com essas 3 Retas NÃO É POSSIVEL fazer um Triangulo!')