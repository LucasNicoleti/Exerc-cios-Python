tc = float(input('Informe a temperatura em ºC:'))
tf = (tc*9/5)+32
tk = tc+273.15
print('A sua temperatura de {:.1f}ºC. Corresponde a:\n{:.1f}ºF \n{}K'.format(tc,tf,tk))