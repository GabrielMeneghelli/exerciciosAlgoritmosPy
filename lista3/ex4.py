# Cálculo do fatorial de N

# Entrada
N = int(input("Digite um número inteiro N: "))

# Processamento
fatorial = 1
for i in range(1, N + 1):
    fatorial *= i

# Saída
print(f"{N}! = {fatorial}")
