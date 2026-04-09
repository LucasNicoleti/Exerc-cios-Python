KM = float(input('Digite a velocidade do seu carro em km/h: '))
if KM <= 80:
    print('Você estava dentro do limite de velocidade!')
else:
    print('Você ultrapassou o limite de velocidade!\nA multa a ser paga é de: R${:.2f}'.format((KM - 80)*7))
