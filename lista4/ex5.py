# Criação de uma matriz identidade 3x3

# Inicialização da matriz 3x3
matriz = []

for i in range(3):
    linha = []
    for j in range(3):
        if i == j:
            linha.append(1)  # Diagonal principal
        else:
            linha.append(0)  # Demais posições
    matriz.append(linha)

# Exibição da matriz
print("Matriz 3x3 identidade:")
for linha in matriz:
    print(linha)
