soma = 0.0
media = 0.0
qtd = 0
aprovados = 0
aluno = 1

print("================================")
print(" CONTROLE DE TURMA")
print("================================")
print()

print(f"Aluno {aluno}")
nota = float(input("Digite a nota (-1 encerra): "))

while nota != -1:
    if nota >= 0 and nota <= 100:
        qtd = qtd + 1
        soma = soma + nota

        if qtd == 1:
            maior = nota
            menor = nota
        else:
            if nota > maior:
                maior = nota
            if nota < menor:
                menor = nota

        if nota >= 60:
            aprovados = aprovados + 1

        aluno = aluno + 1
    else:
        print("ERRO: nota invalida")

    print()
    print(f"Aluno {aluno}")
    nota = float(input("Digite a nota (-1 encerra): "))

print()
print("========== RESULTADO ==========")
if qtd > 0:
    media = soma / qtd
    print(f"Quantidade de alunos: {qtd}")
    print(f"Media da turma: {media:.2f}")
    print(f"Maior nota: {maior:.2f}")
    print(f"Menor nota: {menor:.2f}")
    print(f"Quantidade de aprovados: {aprovados}")
else:
    print("Nenhuma nota foi cadastrada")