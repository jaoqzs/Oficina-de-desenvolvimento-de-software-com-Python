# Crie um algoritmo que receba um produto e o valor do produto
# Se o pagamento for a vista a compra tem um desconto de 10%
# Se não é o valor normal e deve mostrar a quantidade de parcelas e o valor de cada parcela

produto = input("Nome do produto: ")
valor = float(input("Qual o valor do produto? "))
forma = input("Digite (1) para A Vista (10% de desconto) e (2) para parcelado: ")

if forma == "1":
    print(f"O valor total com 10% de desconto é {valor - (valor*0.10)}")
elif forma == "2":
    parcela = int(input("Digite o número de parcelas: "))
    print(f"O {produto} ficará em {parcela}x de R${valor / parcela:.2f}")
else:
    print("Comando inválido digite (1) para A Vista ou (2) para parcelar")
