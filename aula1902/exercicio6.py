print("====SISTEMA DE LOGIN ====")

usuario = {
    "nome de usuario": input("Digite o nome de usuario: "),
    "senha": input("Digite a senha: "),
}

print("Dados do usuario cadastrado:", usuario)
print("Nome de usuario:", usuario["nome de usuario"])
print(type(usuario))
