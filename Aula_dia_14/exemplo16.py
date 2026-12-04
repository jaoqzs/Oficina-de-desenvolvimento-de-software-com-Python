nome = input("Digite o nome do vendendor: ")
salbase = 1750.0
comissao = novoSalario = 0.0

totalVendas = float(input("Digite o valor total das vendas: "))

if totalVendas <= 1000.0:
    comissao = totalVendas * 1/100
elif totalVendas <= 5000.0:
    comissao = totalVendas * 2/100
elif totalVendas <= 10000.0:
    comissao = totalVendas * 3/100
else:
    comissao = totalVendas * 4/100

print(f"O novo salário de {nome} com a comissão foi de: R${comissao + salbase}")
print(f"O salario base é R${salbase}, o valor em vendas foi R${totalVendas} e a comissão aplicada foi R${comissao}")
