print("Cadastro de Conta bancária")

conta = (
    float(input("Digite o numero da conta: ")),
    input("Digite o nome do cliente: "),
    float(input("Digite o saldo da conta: "))
)

print ("Dados da conta cadastrada:", conta)

print("nome do cliente:", conta[1])
print("saldo da conta:", conta[2])

print(type(conta))

