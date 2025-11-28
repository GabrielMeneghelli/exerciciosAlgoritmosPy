# Soma de todos os números pares de 1 até N

# Entrada
N = int(input("Digite o valor de N: "))

# Processamento
soma = 0
for i in range(2, N+1, 2):  # Começa em 2, vai até N, incrementando de 2
    soma += i

# Saída
print("Soma dos pares:", soma)
