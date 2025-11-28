# Geração da tabuada de um número

# Entrada
numero = int(input("Digite o número para gerar a tabuada: "))

# Processamento e saída
for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")
