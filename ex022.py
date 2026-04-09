nome = str(input('Digite seu nome completo: '))
nomesep = nome.split()
nomejun = ''.join(nomesep)

print('''O seu nome maiusculo é: {}.
O seu nome em minúsculo é: {}.
O seu nome tem {} letras.
O seu primeiro nome tem {} letras.'''.format(nome.upper(), nome.lower(), len(nomejun), len(nomesep[0])))

