agenda = {}

quantidades = int(input('Quantas pessoas deseja cadastrar?'))

for m in range(quantidades):
    cpf = input('Digite o cpf: ')
    nome = input('Digite o nome: ')
    idade = input('Digite a idade: ')
    telefone = input ('Digite o telefone: ')

    agenda[cpf] = [nome,idade,telefone]

print ('AGENDA COMPLETA')

for cpf in agenda:
    print(cpf,':',agenda[cpf][0],'-',agenda [cpf][1],'-',agenda[cpf][2])


