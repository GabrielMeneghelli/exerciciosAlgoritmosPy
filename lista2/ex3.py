# Classificação de triângulos

# Entrada
a = float(input("Digite o lado a: "))
b = float(input("Digite o lado b: "))
c = float(input("Digite o lado c: "))

# Verificação de triângulo válido
if (a + b > c) and (a + c > b) and (b + c > a):
    # Classificação
    if a == b == c:
        tipo = "Equilátero"
    elif a == b or a == c or b == c:
        tipo = "Isósceles"
    else:
        tipo = "Escaleno"
    print("Triângulo", tipo)
else:
    print("Não forma um triângulo válido.")
