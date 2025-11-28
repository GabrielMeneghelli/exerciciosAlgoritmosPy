# Verificação de triângulo válido

# Entrada
a = float(input("Digite o lado a: "))
b = float(input("Digite o lado b: "))
c = float(input("Digite o lado c: "))

# Processamento
triangulo_valido = (a + b > c) and (a + c > b) and (b + c > a)

# Saída
print("É válido?", triangulo_valido)
