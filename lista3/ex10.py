# Aproximação de pi usando a série de Leibniz

# Entrada
N = int(input("Digite o número de termos N: "))

# Processamento
pi_aprox = 0.0
for i in range(N):
    termo = ((-1) ** i) / (2 * i + 1)
    pi_aprox += termo

pi_aprox *= 4  # Multiplica por 4 para obter pi

# Saída
print("π ≈ {:.5f}".format(pi_aprox))
