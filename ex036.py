import random
from collections import Counter
Players = ['Brasil','Alemanha','Italia','Argentina','França','Uruguai','Inglaterra','Espanha']
ano = 2026

print('='*10,'LISTA DOS PROXIMOS 50 VENCEDORES DA COPA DO MUNDO','='*10)
vencedores = []

while ano < 2226:
    vencedor = random.choice(Players)
    vencedores.append(vencedor)  
    print(f"{ano}. {vencedor}")
    ano+= 4
contagem = Counter(vencedores)

print('='*10, 'NÚMERO DE VITÓRIAS DE CADA UM', '='*10)
for jogador, vitorias in contagem.items():
    print(f"{jogador}: {vitorias}")


