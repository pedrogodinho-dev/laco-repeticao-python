menu = ('''
Digite 1 para DEPOSITAR
Digite 2 para SACAR
Digite 3 para CONSULTAR SALDO
Digite 4 para ENCERRAR''')

saldo = 1000
qtd_saque = 0
qtd_deposito = 0
print(menu)
opcao = int(input('Digite uma opcao: '))

while opcao != 4:
    if opcao == 1:
        deposito = float(input('Digite o valor que deseja depositar: '))
        if deposito > 0:
            saldo = saldo + deposito
            qtd_deposito = qtd_deposito + 1
            print(f'Você depositou R${deposito} reais seu saldo atual: R${saldo:.2f}')
        else:
            print('Valor invalido para depositar')

    elif opcao == 2:
        sacar = float(input('Digite o valor que deseja sacar: '))
        if sacar <= 0:
            print('Valor invalido para sacar')
        elif sacar > saldo:
            print('Você nao tem esse valor na conta!')
            print('Tente novamente')
        else:
            saldo = saldo - sacar
            qtd_saque = qtd_saque + 1
            print(f'Voce sacou R${sacar} reais e seu saldo atual: R${saldo:.2f}')

    elif opcao == 3:
        print(f'Saldo: R${saldo:.2f}')

    else:
        print('Opção invalida')

    print(menu)
    opcao = int(input('Digite uma opcao: '))

print(f'Você depositou {qtd_deposito} vezes.')
print(f'Você sacou {qtd_saque} vezes.')
print(f'Seu saldo final é de R${saldo:.2f}')