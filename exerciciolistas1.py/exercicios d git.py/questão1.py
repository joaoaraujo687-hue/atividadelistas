numeros = []

quantidade = int(input('Quantos números deseja digitar?'))

for m in range (quantidade):
    numero = int(input('Digite um número inteiro: '))
    numeros.append(numero)

pares = 0
impares = 0

for numero in numeros:
    if numero % 2 == 0:
        pares += 1 
    else:
        impares += 1

print('Lista de números:{}'.format(numeros)) 
print('Quantidades de pares:{}'.format(pares)) 
print('Quantidades de ímpares:{}'.format(impares)) 