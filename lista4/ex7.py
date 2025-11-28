# Leitura e soma de duas matrizes 2x3

# Inicialização das matrizes
matriz1 = []
matriz2 = []

# Leitura da primeira matriz
print("Digite os elementos da primeira matriz 2x3:")
for i in range(2):
    linha = []
    for j in range(3):
        n = float(input(f"Matriz1[{i}][{j}]: "))
        linha.append(n)
    matriz1.append(linha)

# Leitura da segunda matriz
print("\nDigite os elementos da segunda matriz 2x3:")
for i in range(2):
    linha = []
    for j in range(3):
        n = float(input(f"Matriz2[{i}][{j}]: "))
        linha.append(n)
    matriz2.append(linha)

# Soma das matrizes
matriz_resultante = []
for i in range(2):
    linha = []
    for j in range(3):
        linha.append(matriz1[i][j] + matriz2[i][j])
    matriz_resultante.append(linha)

# Exibição da matriz resultante
print("\nMatriz resultante da soma:")
for linha in matriz_resultante:
    print(linha)
