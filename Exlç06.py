maior_peso = menor_peso = 0
maior_altura = menor_altura = 0
media_altura = media_peso = 0
nome_mais_alta = nome_mais_peso = ''

TOTAL_PESSOAS = 10

for i in range(1, TOTAL_PESSOAS + 1):
    nome = input(f'Digite o nome da {i} pessoa: ')
    altura = float(input(f'Digite a altura da {i} pessoa: '))
    peso = float(input(f'Digite o peso da {i} pessoa: '))
    media_peso += peso
    media_altura += altura
    if i == 1:
        maior_altura = altura
        menor_altura = altura
        nome_mais_alta = nome
        maior_peso = peso
        menor_peso = peso
        nome_mais_peso = nome
    else:
        if altura > maior_altura:
            maior_altura = altura
            nome_mais_alta = nome
        if altura < menor_altura:
            menor_altura = altura
        if peso > maior_peso:
            maior_peso = peso
            nome_mais_peso = nome
        if peso < menor_peso:
            menor_peso = peso
tot_peso = media_peso / TOTAL_PESSOAS
tot_altura = media_altura / TOTAL_PESSOAS

print(f'A maior altura é : {maior_altura}')
print(f'A menor altura é : {menor_altura}')
print(f'O maior peso é : {maior_peso}')
print(f'O menor peso é : {menor_peso}')
print(f'A media das alturas é : {tot_altura:.2f}')
print(f'A media dos pesos é : {tot_peso:.2f}')
print(f'''Nome da pessoa mais alta: {nome_mais_alta}
Nome da pessoa mais pesada: {nome_mais_peso}''')