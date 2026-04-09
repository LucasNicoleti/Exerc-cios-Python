import math
a = float(input('Digite o ângulo que você deseja: '))
sa = math.sin(math.radians(a))
sc = math.cos(math.radians(a))
st = math.tan(math.radians(a))
print('O ângulo de {:.1f} tem o SENO de {:.2f}'.format(a, sa))
print('O angulo de {:.1f} tem o COSSENO de {:.2f}'.format(a, sc))
print('O angulo de {:.1f} tem a TANGENTE de {:.2f}'.format(a, st))

