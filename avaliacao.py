# ### Requisitos Funcionais:

# 1. O programa deve primeiro perguntar quantos alunos serão cadastrados.
# 2. Use um laço de repetição (`for` ou `while`) para solicitar os dados de cada aluno.
# 3. Para cada aluno, o programa deve pedir o **nome** e **três notas**. Armazene esses dados de forma organizada, utilizando uma lista principal para guardar os dados da turma.
# 4. Após coletar os dados de um aluno, calcule sua **média**.
# 5. Use uma estrutura condicional (`if`, `elif`, `else`) para determinar a **situação** do aluno com base nas seguintes regras:
#     - **Aprovado:** Média >= 7.0
#     - **Recuperação:** Média >= 5.0 e < 7.0
#     - **Reprovado:** Média < 5.0
# 6. Ao final do cadastro de todos os alunos, o programa deve exibir um resumo da turma, mostrando o nome, as notas, a média e a situação de cada aluno.

turma = []

qtd = int(input("Quantos alunos deseja cadastrar? "))

for i in range(qtd):
    print(f"Aluno {i + 1}")
    
    nome = input("Nome do aluno: ")

    nota1 = float(input("Nota 1: "))
    nota2 = float(input("Nota 2: "))
    nota3 = float(input("Nota 3: "))

    notas = [nota1, nota2, nota3]

    # Calcular a média
    media = (nota1 + nota2 + nota3) / 3

    # Verificar situação do aluno
    if media >= 7:
        situacao = "✅Aprovado ✅"
    elif media >= 5:
        situacao = "🟨Recuperação 🟨"
    else:
        situacao = "❌ Reprovado ❌"

    # Criar lista  aluno
    aluno = [nome, notas, media, situacao]

    # Adiciona o aluno na turma usando += [aluno]
    turma += [aluno]

# boletim da turma
print("==== Boletim da Turma ====")

for aluno in turma:
    print(f"Nome do aluno: {aluno[0]}")
    print(f"Média: {aluno[2]:.2f}")
    print(f"Situação: {aluno[3]}")
