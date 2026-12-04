qtdDias = 0
op = 0
pag = troco = valor = 0.0
status = "Disponivel"
while op != 7:
    print("\n --- Aluguel Fametro ---")
    print("\n 1 - GOL - R$90,00 A DIARIA ")
    print("\n 2 - POLO - R$110,00 A DIARIA ")
    print("\n 3 - DOLPHIN - R$220,00 A DIARIA ")

    op = int(input("\nDigite o codigo do carro para alugar: "))
    match(op):
        case 1:
            print("\n VOCÊ ESCOLHEU O GOL - R$90,00 A DIARIA ")
            valor = 90.00
        case 2:
             print("\n VOCÊ ESCOLHEU O POLO - R$110,00 A DIARIA ")
             valor = 110.00
        case 3:
             print("\n VOCÊ ESCOLHEU O DOLPHIN - R$220,00 A DIARIA ")
             valor = 220.00
        case 7:
            print("\nSaindo do sistema...")
            break
        case _:
            print("\nOpção inválida! Tente novamente.")
            continue

    qtdDias = int(input("\nDigite a quantidade de Dias: "))
    valorAluguel = qtdDias *valor
    print(f"\nO valor do aluguel é R${valorAluguel}")
        
    pag = float(input("\nDigite o valor a pagar: "))
    troco = pag-valorAluguel
    print(f"\nOvalor do troco é R${troco}")
    print("-"*30)
