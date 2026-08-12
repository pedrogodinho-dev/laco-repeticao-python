windows = 0
linux = 0
macos = 0
outro = 0
tot_votos = 0
print("""Opções de votos:
Digite 1: Windows
Digite 2: Linux
Digite 3: Macos
Digite 4: Outro""")

voto = int(input('Digite voto de escolha: '))

while voto != 0:
    if voto == 1:
        windows += 1
        tot_votos += 1
    elif voto == 2:
        linux += 1
        tot_votos += 1
    elif voto == 3:
        macos += 1
        tot_votos += 1
    elif voto == 4:
        outro += 1
        tot_votos += 1
    else:
        print('Voto invalido')
    voto = int(input('Digite voto de escolha: '))

print('Total de votos: ', tot_votos)
if tot_votos > 0:
    p_win = (windows / tot_votos) * 100
    p_lin = (linux / tot_votos) * 100
    p_mac = (macos / tot_votos) * 100
    p_out = (outro / tot_votos) * 100

    print(f'Windows: {windows} voto(s) ({p_win:.1f}%)')
    print(f'Linux:   {linux} voto(s) ({p_lin:.1f}%)')
    print(f'macOS:   {macos} voto(s) ({p_mac:.1f}%)')
    print(f'Outro:   {outro} voto(s) ({p_out:.1f}%)\n')

    maior = windows
    vencedor = 'Windows'

    if linux > maior:
        maior = linux
        vencedor = 'Linux'
    if macos > maior:
        maior = macos
        vencedor = 'macOS'
    if outro > maior:
        maior = outro
        vencedor = 'Outro'

    empates = 0
    if windows == maior:
        empates += 1
    if linux == maior:
        empates += 1
    if outro == maior:
        empates += 1
    if macos == maior:
        empates += 1

    if empates == 1:
        print(f'Vencedor: {vencedor} com {maior} voto(s)')
    else:
        print(f'Houve um empate no 1 lugar com {maior} voto(s) cada.')
else:
    print('Nenhum voto foi registrado')