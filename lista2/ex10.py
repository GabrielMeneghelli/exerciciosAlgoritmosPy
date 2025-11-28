import math

# Menu de operações
print("Escolha a operação:")
print("1 - Potência (num1^num2)")
print("2 - Raiz quadrada (√num1)")
print("3 - Logaritmo natural (ln(num1))")
print("4 - Módulo (|num1|)")

# Entrada
op = int(input("Digite o código da operação (1-4): "))

# Processamento e saída
if op == 1:
    num1 = float(input("Digite o valor de num1: "))
    num2 = float(input("Digite o valor de num2: "))
    resultado = num1 ** num2
    print(f"{num1}^{num2} = {resultado}")
elif op == 2:
    num1 = float(input("Digite o valor de num1: "))
    if num1 >= 0:
        resultado = math.sqrt(num1)
        print(f"√{num1} = {resultado}")
    else:
        print("Erro: não é possível calcular a raiz quadrada de número negativo.")
elif op == 3:
    num1 = float(input("Digite o valor de num1: "))
    if num1 > 0:
        resultado = math.log(num1)
        print(f"ln({num1}) = {resultado}")
    else:
        print("Erro: logaritmo natural só é definido para números positivos.")
elif op == 4:
    num1 = float(input("Digite o valor de num1: "))
    resultado = abs(num1)
    print(f"|{num1}| = {resultado}")
else:
    print("Opção inválida.")
