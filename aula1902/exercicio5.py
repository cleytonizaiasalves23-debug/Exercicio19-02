print("====CADASTRO DE CLIENTE ====")

cliente = {
    "nome do cliente": input("Digite o nome do cliente: "),
    "idade do cliente": int(input("Digite a idade do cliente: ")),
    "cidade do cliente": input("Digite a cidade do cliente: "),
    "telefone do cliente": input("Digite o telefone do cliente: "),
}
print("Dados do cliente cadastrado:", cliente)
print("Nome do cliente:", cliente["nome do cliente"])

print(type(cliente))
