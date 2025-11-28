# Encontrar o maior valor em um vetor de 8 números reais

# Inicialização do vetor
numeros = []

# Leitura de 8 números reais
for i in range(8):
    n = float(input(f"Digite o {i+1}º número: "))
    numeros.append(n)

# Encontrar o maior valor
maior = max(numeros)

# Saída
print("Vetor:", numeros)
print("Maior valor:", maior)
