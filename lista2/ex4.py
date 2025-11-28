# Cálculo de desconto baseado no valor da compra

# Entrada
valor = float(input("Digite o valor da compra: R$ "))

# Processamento
if valor >= 500:
    desconto = 0.10   # 10%
elif valor >= 300:
    desconto = 0.05   # 5%
else:
    desconto = 0.0    # sem desconto

valor_final = valor * (1 - desconto)

# Saída
print("Valor com desconto: R$ {:.2f}".format(valor_final))
