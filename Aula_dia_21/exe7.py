#Crie um algortimo para contar quantos produtos foram informados
#Ate o usuario digitar sair

x = "sair"
produto = nomeMaior = nomeMenor = ""
preco = soma = maiorValor = 0.0
menorValor = 10000
cont = 0

while produto != x:
    produto = input("Digite um produto ou digite sair para fechar o programa: ")
    if produto == x:
        break
    else:
        preco = float(input("Digite um preço do produto: "))
        if(preco > maiorValor):
            maiorValor = preco
            nomeMaior = produto
        if(preco < menorValor):
            menorValor = preco
            nomeMenor = produto
        print(f"{produto} cadastrado com sucesso")
        print("-"*20)
        cont = cont + 1
        soma += preco

print(f"\nTotal de produtos cadastrado: {cont}")
print(f"\nO produto mais caro: {nomeMaior} e o preço R${maiorValor}")
print(f"\nO produto mais barato: {nomeMenor} e o preço R${menorValor}")
print(f"\nA soma de todos os preços: R${soma}")
print(f"\nA media de preços de todos os produtos: R$ {soma/cont}")
