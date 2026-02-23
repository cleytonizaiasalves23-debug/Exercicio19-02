produtos = [ 
    input("Digite o primeiro produto: "),
    input("Digite o segundo produto: "),
    input("Digite o terceiro produto: "),
    input("Digite o quarto produto: "),
]
precos = [
    float(input("Digite o preço do primeiro produto: ")),
    float(input("Digite o preço do segundo produto: ")),
    float(input("Digite o preço do terceiro produto: ")),
    float(input("Digite o preço do quarto produto: ")),
] 

print("lista de produtos:", produtos)
print("lista de preços:", precos)

print("Primeiro produto:", produtos[0], "preço:", precos[0])
print("Ultimo produto:", produtos[3], "preço:", precos[3])


total = precos[0] + precos[1] + precos[2] + precos[3]
print("Valor total dos produtos:", total)

novo_produto = input("Digite o nome do novo produto para trocar pelo produto1: ")
produtos[0] = novo_produto

print("Nova lista de produtos:", produtos)