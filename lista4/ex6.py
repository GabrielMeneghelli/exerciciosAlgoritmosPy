# Leitura do vetor
vetor = []
for i in range(15):
    n = int(input(f"Digite o {i+1}º número: "))
    vetor.append(n)

# Valor a ser buscado
valor = int(input("Digite o valor a ser buscado: "))

# Busca do valor no vetor
if valor in vetor:
    posicao = vetor.index(valor)  # retorna a primeira posição encontrada
    print(f"O valor {valor} foi encontrado na posição {posicao}.")
else:
    print(f"O valor {valor} não foi encontrado no vetor.")
6
