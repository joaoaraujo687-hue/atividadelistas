def numeros_pares(lista):
    pares = []
    for numero in lista:
        if numero % 2 == 0:
            pares.append(numero)
    return pares


numeros = []


quantidade = int(input("Quantos números deseja digitar? "))


for i in range(quantidade):
    numero = int(input("Digite um número: "))
    numeros.append(numero)


print("Números pares:", numeros_pares(numeros))