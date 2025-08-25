# Solicita dados do aluno
nome_aluno = input("Digite o nome do aluno: ")
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

# Calcula soma e média
soma = nota1 + nota2 + nota3
media = soma / 3

# Exibe os resultados
print("A soma do", nome_aluno, "é", soma)
print("A média do", nome_aluno, "é", media)