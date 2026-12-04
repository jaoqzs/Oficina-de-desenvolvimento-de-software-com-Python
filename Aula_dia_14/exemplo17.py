op = 0
pag = troco = x = soma = 0.0

for i in range(3):
    print("### SISTEMA DE VENDAS ###")
    print("(1) 1 X - SALADA + SUCO 250ML = R$12.00")
    print("(2) 2 X - SALADA + SUCO 250ML = R$22.00")
    print("(3) X - BURGER + SUCO 250ML = R$8.00")
    print("(4) X - TUDO + REFRI LATA = R$20.00")

    op = int(input("Digite o número do combo: "))

    match(op):
        case 1:
            print("X - SALADA + SUCO 250ML = R$12.00")
            x = 12.00
        case 2:
            print("2 X - SALADA + SUCO 250ML = R$22.00")
            x = 22.00
        case 3:
            print("X - BURGER + SUCO 250ML = R$8.00")
            x = 8.00
        case 4:
            print("X- TUDO + REFRI LATA = R$20.00")
            x = 20.00
        case _:
            print("Opção inválida")
            x = 0.0
            
    soma+=x
    print(f"\nO total R${soma}")

pag = float(input("\nDigite o pagamento: "))
print(f"\nO troco é R$ {pag-soma}")
