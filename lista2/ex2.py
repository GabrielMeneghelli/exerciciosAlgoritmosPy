# Cálculo da média e situação do aluno

# Entrada
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

# Processamento
media = (nota1 + nota2 + nota3) / 3

# Verificação da situação
if media >= 7:
    situacao = "Aprovado!"
elif media >= 5:
    situacao = "Recuperação"
else:
    situacao = "Reprovado"

# Saída
print("Média = {:.1f}. {}".format(media, situacao))