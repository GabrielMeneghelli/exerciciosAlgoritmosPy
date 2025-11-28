# Multiplicação de matrizes A (2x3) e B (3x2)

# Leitura da matriz A (2x3)
A = []
print("Digite os elementos da matriz A (2x3):")
for i in range(2):
    linha = []
    for j in range(3):
        n = float(input(f"A[{i}][{j}]: "))
        linha.append(n)
    A.append(linha)

# Leitura da matriz B (3x2)
B = []
print("\nDigite os elementos da matriz B (3x2):")
for i in range(3):
    linha = []
    for j in range(2):
        n = float(input(f"B[{i}][{j}]: "))
        linha.append(n)
    B.append(linha)

# Inicialização da matriz resultante C (2x2) com zeros
C = [[0 for j in range(2)] for i in range(2)]

# Multiplicação de matrizes
for i in range(2):
    for j in range(2):
        for k in range(3):
            C[i][j] += A[i][k] * B[k][j]

# Exibição da matriz resultante
print("\nMatriz resultante C (2x2):")
for linha in C:
    print(linha)
