s = float(input('Digite o seu sálario: R$'))
if s > 1250:
    print('O seu sálario foi reajustado para: R${:.2f}'.format(s + (s * (10/100))))
else:
    print('O seu sálario foi reajustado para: R${:.2f}'.format(s + (s * (15 / 100))))