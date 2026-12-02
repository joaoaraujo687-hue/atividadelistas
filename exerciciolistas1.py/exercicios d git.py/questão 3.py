palavras = []

quantidades = int(input('Quantas palavras deseja digitar? '))

for m in range (quantidades):
    palavra = input('Digite uma palavra: ')
    palavras.append(palavra)

maior = palavras [0]

for palavra in palavras: 
    if len(palavra) > len(maior):
        maior = palavra

print('nlista:',palavras)
print('Maior palavra: ',maior)
print('Quantidade de caracteres', len(maior))

