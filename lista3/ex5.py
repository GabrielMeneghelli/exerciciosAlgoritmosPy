# Geração da sequência de Fibonacci

# Entrada
N = int(input("Digite o número de termos N: "))

# Processamento
fib = []

if N >= 1:
    fib.append(0)
if N >= 2:
    fib.append(1)

for i in range(2, N):
    fib.append(fib[i-1] + fib[i-2])

# Saída
print(", ".join(str(num) for num in fib))
