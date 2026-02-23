print("Bem-vindo ao sistema de controle de estoque!")

estoque = [ 
    input("Digite o primeiro produto: "),
    input("Digite o segundo produto: "),
    input("Digite o terceiro produto: "),
    input("Digite o quarto produto: "),
]
quantidades = [
    int(input("Digite a quantidade do primeiro produto: ")),
    int(input("Digite a quantidade do segundo produto: ")),
    int(input("Digite a quantidade do terceiro produto: ")),
    int(input("Digite a quantidade do quarto produto: ")),
]

total_estoque = quantidades[0] + quantidades[1] + quantidades[2] + quantidades[3]

print("lista completa do estoque:", estoque)

print("estoque do primeiro produto:", estoque[0], "quantidade:", quantidades[0])
print("Ultimo produto:", estoque[3], "quantidade:", quantidades[3])

print("Quantidade total do estoque:", total_estoque)