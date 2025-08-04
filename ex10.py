compra= float(input('digite o valor da sua compra: '))

if compra >= 100:
    desconto= 0.10*compra
    valorcomdesc= compra-desconto
    print(f'você recebeu um desconto de 10% no valor de {desconto} sua compra ficou {valorcomdesc}')
else:
    print(f'sua compra ficou no valor de {compra}')


    ## ALUNO: NICOLAS RODRIGUES DA SILVEIRA