# Crie um algoritmo que receba um produto e o valor do produto
# Se o pagamento for a vista a compra tem um desconto de 10%
# Se não é o valor normal e deve mostrar a quantidade de parcelas e o valor de cada parcela

produto = input("Nome do produto: ")
valor = float(input("Qual o valor do produto? "))
forma = input("Digite (1) para A Vista (10% de desconto) e (2) para parcelado: ")

if forma == "1":
    print(f"O valor total de {valor} com 10% de desconto é {valor - (valor*0.10)}")
else:
    parcela = int(input("Digite o número de parcelas: "))
    if parcela <= 3:
        print(f"O {produto} ficará em {parcela}x de R${valor / parcela:.2f} sem juros")
    else:
        juros = valor / parcela * 1.03
        print(f"O {produto} ficará em {parcela}x de R${juros} com juros (3%), total da compra {juros * parcela}")
