al = int(input('Por quantos dias o carro foi alugado? '))
km = float(input('Quantos Km foram percorridos? '))
pap = (al*60)+(km*0.15)
print('Você usou o seu carro por {} dias e andou {:.1f}km.\nO valor total a ser pago é de R${:.2f}'.format(al, km, pap))