import random
NPC = random.randint(0, 5)
NPS = int(input('Digite um número entre 0 e 5: '))
print('O Número que VOCÊ escolheu é {} e o Número que foi escolhido pelo COMPUTADOR é {}'.format(NPS, NPC))
if NPC == NPS:
    print('Você ACERTOU, PARABENS!!!')
else:
    print('Você ERROU!!!')
