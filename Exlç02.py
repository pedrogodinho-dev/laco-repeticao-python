valor_produtos = 1
total_compra = 0
qtd_produtos = 0
valor_medio = 0
mais_caro = 0
mais_barato = 0

while valor_produtos != 0:
    valor_produtos = float(input('Digite o valor do produto: '))
    if valor_produtos > 0:
        total_compra += valor_produtos
        qtd_produtos += 1
        if qtd_produtos == 1:
            mais_barato = valor_produtos
            mais_caro = valor_produtos
        else:
            if valor_produtos > mais_caro:
                mais_caro = valor_produtos
            if valor_produtos < mais_barato:
                mais_barato = valor_produtos
if qtd_produtos > 0:
    valor_medio = total_compra / qtd_produtos
print(f'O total da compra foi R${total_compra:.2f}')
print(f'A quantidade de produtos foi de {qtd_produtos}')
print(f'O valor medio dos produtos foi R${valor_medio:.2f}')
print(f'O maior valor do produto foi R${mais_caro}')
print(f'O menor valor do produto foi R${mais_barato}')