# Verificação dupla: num1 maior que num2 e diferença maior que 10

# Entrada
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

# Processamento
resultado = (num1 > num2) and ((num1 - num2) > 10)

# Saída
print(resultado)
