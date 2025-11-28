# Verificação de senha segura

# Entrada
senha = input("Digite a senha: ")

# Processamento
tem_tamanho = len(senha) >= 8
tem_numero = any(char.isdigit() for char in senha)
tem_maiuscula = any(char.isupper() for char in senha)

senha_segura = tem_tamanho and tem_numero and tem_maiuscula

# Saída
print(senha_segura)
