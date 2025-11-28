# Verificação se um número é primo

# Entrada
N = int(input("Digite um número inteiro N: "))

# Processamento
if N <= 1:
    primo = False
else:
    primo = True
    for i in range(2, int(N**0.5) + 1):
        if N % i == 0:
            primo = False
            break

# Saída
if primo:
    print(f"{N} é primo")
else:
    print(f"{N} não é primo")
