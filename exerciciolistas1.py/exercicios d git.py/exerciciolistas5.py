import random 

nomes = []
nomes.append(input('Digite o nome da primeira pessoa: '))
nomes.append(input('Digite o nome da segunda pessoa: '))
nomes.append(input('Digite o nome da terceira pessoa: '))

sorteado = random.choice (nomes)

print('O ganhador da rifa foi:{}'.format(sorteado))