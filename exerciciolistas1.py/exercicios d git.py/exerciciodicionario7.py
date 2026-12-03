principal = {}
backup = {}

while True:
    chave = input("Digite a chave (ou 'sair' para encerrar): ")

    if chave.lower() == "sair":
        break

    valor = input("Digite o valor: ")

    principal[chave] = valor

    backup[chave] = valor
    if len(principal) == 5:
        print("Dados do dicionário principal:")
        print(principal)
        principal.clear()

print("Dicionário principal:", principal)
print("Dicionário de backup:", backup)