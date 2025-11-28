# Leitura da matriz 3x3 do jogo da velha
tabuleiro = []

print("Digite o tabuleiro do jogo da velha (X, O ou espaço):")
for i in range(3):
    linha = []
    for j in range(3):
        valor = input(f"Posição [{i+1}][{j+1}]: ").upper()
        while valor not in ['X', 'O', ' ']:
            valor = input("Digite apenas X, O ou espaço: ").upper()
        linha.append(valor)
    tabuleiro.append(linha)

# Função para verificar vencedor
def verificar_vencedor(tab):
    # Verifica linhas
    for linha in tab:
        if linha[0] == linha[1] == linha[2] != ' ':
            return linha[0]
    # Verifica colunas
    for j in range(3):
        if tab[0][j] == tab[1][j] == tab[2][j] != ' ':
            return tab[0][j]
    # Verifica diagonais
    if tab[0][0] == tab[1][1] == tab[2][2] != ' ':
        return tab[0][0]
    if tab[0][2] == tab[1][1] == tab[2][0] != ' ':
        return tab[0][2]
    # Nenhum vencedor
    return None

# Verificação do vencedor
vencedor = verificar_vencedor(tabuleiro)

# Saída
if vencedor == 'X':
    print("X venceu")
elif vencedor == 'O':
    print("O venceu")
else:
    print("Empate")
