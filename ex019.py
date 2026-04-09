import random
a1 = str(input('Primeiro Aluno: '))
a2 = str(input('Segundo Aluno: '))
a3 = str(input('Terceiro Aluno: '))
a4 = str(input('Querceiro Aluno: '))
Aluno = random.choice([a1, a2, a3, a4])
print('O(a) aluno(a) esolhido(a) foi {}'.format(Aluno))