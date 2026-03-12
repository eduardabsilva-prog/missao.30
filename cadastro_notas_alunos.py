alunos = []

# quantidade de alunos
while True:
    quantidade_alunos = int(input("Digite o número de alunos que serão cadastrados: "))

    if quantidade_alunos < 3:
        print("Informe no mínimo 3 alunos.")
    else:
        break

for i in range(quantidade_alunos):

    nome = input("Qual o nome do aluno? ")

    lista_notas = []

    # coletar 3 notas
    for j in range(3):

        while True:
            nota = float(input("Digite a nota do aluno: "))

            if nota < 0 or nota > 10:
                print("Nota inválida. Digite entre 0 e 10.")
            else:
                lista_notas.append(nota)
                break

    # cálculo da média
    media = (lista_notas[0] + lista_notas[1] + lista_notas[2]) / 3

    # situação do aluno
    if media >= 7:
        situacao = "Aprovado"
    elif media >= 5:
        situacao = "Recuperação"
    else:
        situacao = "Reprovado"

    alunos.append([nome, lista_notas[0], lista_notas[1], lista_notas[2], media, situacao])

print("\nLista de alunos:")
for aluno in alunos:
    print(aluno)
        
    








        
