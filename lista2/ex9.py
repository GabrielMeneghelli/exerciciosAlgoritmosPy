# Cálculo do IMC e classificação

# Entrada
peso = float(input("Digite o peso (kg): "))
altura = float(input("Digite a altura (m): "))

# Processamento
imc = peso / (altura ** 2)

# Classificação
if imc < 18.5:
    classificacao = "Abaixo do peso"
elif imc < 25:
    classificacao = "Peso normal"
elif imc < 30:
    classificacao = "Sobrepeso"
else:
    classificacao = "Obesidade"

# Saída
print("IMC = {:.2f}. {}".format(imc, classificacao))
