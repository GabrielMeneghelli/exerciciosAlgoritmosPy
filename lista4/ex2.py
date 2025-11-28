# Cálculo da média das notas da turma

# Inicialização do vetor
notas = []

# Leitura das notas de 10 alunos
for i in range(10):
    nota = float(input(f"Digite a nota do {i+1}º aluno: "))
    notas.append(nota)

# Cálculo da média
media = sum(notas) / len(notas)

# Saída
print("Notas da turma:", notas)
print("Média da turma: {:.2f}".format(media))
