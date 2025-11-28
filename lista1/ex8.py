# Cálculo do salário líquido

# Entrada
salario_bruto = float(input("Digite o salário bruto: R$ "))

# Processamento
desconto_inss = salario_bruto * 0.10          # 10% de INSS
salario_apos_inss = salario_bruto - desconto_inss

desconto_ir = salario_apos_inss * 0.15       # 15% de IR
salario_liquido = salario_apos_inss - desconto_ir

# Saída
print("Salário líquido: R$ {:.2f}".format(salario_liquido))
