pessoas = {}
menores = {}

quantidade = int(input("Quantas pessoas deseja cadastrar? "))

for m in range(quantidade):
    print(f"Cadastro da pessoa {m + 1}")

    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))
    cpf = input("Digite o CPF: ")

    pessoas[cpf] = {
        "nome": nome,
        "idade": idade,
        "cpf": cpf
    }

for cpf, dados in list(pessoas.items()):
    if dados["idade"] < 18:
        menores[cpf] = dados
        del pessoas[cpf]

print("Pessoas maiores ou iguais a 18 anos")
print(pessoas)

print("Pessoas menores de 18 anos")
print(menores)