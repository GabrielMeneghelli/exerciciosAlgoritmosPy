# Calculadora simples com código de operação

# Entrada
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
op = int(input("Digite o código da operação (1=Soma, 2=Subtração, 3=Multiplicação, 4=Divisão): "))

# Processamento e saída
if op == 1:
    resultado = num1 + num2
    print("Resultado:", resultado)
elif op == 2:
    resultado = num1 - num2
    print("Resultado:", resultado)
elif op == 3:
    resultado = num1 * num2
    print("Resultado:", resultado)
elif op == 4:
    if num2 != 0:
        resultado = num1 / num2
        print("Resultado:", resultado)
    else:
        print("Erro: divisão por zero.")
else:
    print("Operação inválida.")
