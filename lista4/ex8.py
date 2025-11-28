# Leitura das temperaturas de 7 dias
temperaturas = []

for i in range(7):
    temp = float(input(f"Digite a temperatura do dia {i+1}: "))
    temperaturas.append(temp)

# Cálculo da temperatura média
media = sum(temperaturas) / len(temperaturas)

# Maior e menor temperatura
maior = max(temperaturas)
menor = min(temperaturas)

# Quantos dias ficaram acima da média
dias_acima_media = sum(1 for temp in temperaturas if temp > media)

# Saída
print("\nTemperaturas da semana:", temperaturas)
print("Temperatura média: {:.2f}".format(media))
print("Maior temperatura:", maior)
print("Menor temperatura:", menor)
print("Dias acima da média:", dias_acima_media)
