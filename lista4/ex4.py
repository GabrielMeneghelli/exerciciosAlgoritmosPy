# Leitura de 6 números e exibição na ordem inversa

# Inicialização do vetor
numeros = []

# Leitura dos 6 números
for i in range(6):
    n = float(input(f"Digite o {i+1}º número: "))
    numeros.append(n)

# Exibição na ordem inversa
print("Números na ordem inversa:")
for n in reversed(numeros):
    print(n)
