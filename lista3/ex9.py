# Cálculo do MDC usando o algoritmo de Euclides

# Entrada
a = int(input("Digite o primeiro número (a): "))
b = int(input("Digite o segundo número (b): "))

# Processamento
x, y = a, b
while y != 0:
    x, y = y, x % y

mdc = x

# Saída
print(f"MDC({a}, {b}) = {mdc}")
