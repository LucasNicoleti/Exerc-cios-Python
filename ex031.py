vk = int(input('Qual a distância da sua viagem em km/h? '))
if vk <= 200:
    print('O valor de sua viagem será de R${:.2f}'.format(vk*0.50))
else:
    print('O valor de sua viagem será de R${:.2f}'.format(vk*0.45))