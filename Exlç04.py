media = 0
tot_pessoas = 0
qtd_maior = 0
qtd_menor = 0
maior_idade = 0
menor_idade = 0

idade = int(input('Qual a sua idade: '))
while idade != 0:
    if idade > 0 and idade <=100:
        tot_pessoas += 1
        media = media + idade
        if tot_pessoas == 1:
            maior_idade = idade
            menor_idade = idade
        else:
            if idade > maior_idade:
                maior_idade = idade
            if idade < menor_idade:
                menor_idade = idade
        if idade >= 18:
            qtd_maior += 1
        else:
            qtd_menor += 1
    else:
        print('Idade invalida')

    idade = int(input('Qual a sua idade: '))

if tot_pessoas > 0:
    media_idade = media / tot_pessoas
    print(f'Total de pessoas maiores de idade: {qtd_maior}')
    print(f'Total de pessoas menores de idade: {qtd_menor}')
    print(f'Media das idades: {media_idade:.2f}')
    print(f'Maior idade: {maior_idade}')
    print(f'Menor idade: {menor_idade}')
else:
    print('Nenhuma idade invalida foi cadastrada')