print("==== SISTEMA DE PRODUTOS  ====")

produto = input("Digite o nome do produto: ")
preco = float(input("Digite o preço do produto: "))
quantidade = int(input("Digite a quantidade do produto: "))

produto_cadastrado = (produto, preco)
produto_quantidade = {"quantidade": quantidade} 

produto = []
produto.append({
    "dados": produto_cadastrado,
    "quantidade": produto_quantidade
})

print("Produto cadastrado:", produto)
print("Nome do produto:", produto[0]["dados"][0])
print("Preço do produto:", produto[0]["dados"][1])
print("Quantidade do produto:", produto[0]["quantidade"]["quantidade"])
print(type(produto))

print("==== SISTEMA DE PRODUTOS  ====")