def calcula_area_círculo(r):
    return (r*r) * 3,14

def calcula_area_triângulo(b,h):
    return (b * h) /2

def calcula_area_retangulo(b,h):
    return (b * h)

while True:
    print('Cálculo das áreas de figuras geométricas')
    print('01.CÍRCULO')
    print('02.TRIÂNGULO')
    print('03.RETÂNGULO')
    print('04.SAIR')

    resposta = int(input('Qual área você quer calcular?: '))
    if resposta == 1:
        raio = float(input('Qual o valor do raio?: '))
        area_círculo = calcula_area_círculo (raio)
        print('O valor da área do seu círculo é:{}'.format(area_círculo))
    elif resposta == 2:
        base = float(input('Qual o valor da base?: '))
        altura = float(input('Qual o valor da altura?: '))
        area_triângulo = calcula_area_triângulo (base,altura)
        print('A área do triângulo é:{}'.format(area_triângulo))
    elif resposta == 3:
        base = float(input('Qual o valor da base?: '))
        altura = float(input('Qual o valor da altura?: '))
        area_retângulo = calcula_area_retangulo(base,altura)
        print ('A área do retângulo é:{}'.format(area_retângulo))
    elif resposta == 4:
        print('Obrigado')
        break
