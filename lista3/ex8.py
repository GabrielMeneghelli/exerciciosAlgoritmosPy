# Conversão de decimal para binário usando divisões sucessivas

# Entrada
decimal = int(input("Digite um número decimal: "))

# Processamento
if decimal == 0:
    binario = "0"
else:
    binario = ""
    n = decimal
    while n > 0:
        binario = str(n % 2) + binario
        n = n // 2

# Saída
print(f"Binário: {binario}")
