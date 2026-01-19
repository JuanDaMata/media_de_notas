numero_de_alunos = int(input("Digite a quantidade de alunos: "))

soma_todas_medias = 0 

for i in range(numero_de_alunos):
    aluno = input("Digite o nome do aluno(a): ")

    nota_1 = float(input("Digite a 1ª nota: "))
    nota_2 = float(input("Digite a 2ª nota: "))
    nota_3 = float(input("Digite a 3ª nota: "))

    media = (nota_1 + nota_2 + nota_3) / 3
    soma_todas_medias += media

    situacao = "Aprovado(a)" if media >= 7 else "Reprovado(a)"

    print(f"""
        Aluno(a): {aluno}
        Notas: {nota_1}, {nota_2}, {nota_3}
        Média: {media:.2f}
        Situação: {situacao}
    """)
    print("=" * 60)

if numero_de_alunos > 0:
    media_total = soma_todas_medias / numero_de_alunos
    print(f"A média geral da turma foi: {media_total:.2f}")
else:
    print("A quantidade de alunos deve ser informada.")