# Soma de elementos de um vetor

# Inicialização do vetor
numeros = []

# Leitura de 5 números inteiros
for i in range(5):
    n = int(input(f"Digite o {i+1}º número: "))
    numeros.append(n)

# Cálculo da soma
soma = sum(numeros)

# Saída
print("Vetor:", numeros)
print("Soma de todos os elementos:", soma)
