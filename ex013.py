s = float(input('Digite seu salário: R$'))
a = (s*0.15)
sa = (s+a)
print('Seu salário era de R${:.2f}, com o aumento de 15%, agora seu salário é de R${:.2f}.'.format(s,sa))