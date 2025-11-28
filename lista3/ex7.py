# Cálculo da soma da série harmônica

# Entrada
N = int(input("Digite o número de termos N: "))

# Processamento
soma = 0.0
for i in range(1, N + 1):
    soma += 1 / i

# Saída
print("S ≈ {:.5f}".format(soma))
