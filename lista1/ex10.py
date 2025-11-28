# Cálculo da resistência equivalente em paralelo

# Entrada
r1 = float(input("Digite o valor do resistor r1 (ohms): "))
r2 = float(input("Digite o valor do resistor r2 (ohms): "))

# Processamento
req = (r1 * r2) / (r1 + r2)

# Saída
print("Resistência equivalente =", req, "ohms")
