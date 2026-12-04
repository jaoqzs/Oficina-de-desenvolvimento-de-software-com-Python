#Crie um algortimo para entrar com um modelo de uma carro e um valor dele
#Ao final deve mostrar o total de preço de todos os carros somados
#Cadastre 4 carros

soma = 0.0
maiorPreco = None
maiorModelo = ""
menorPreco = None
menorModelo = ""

for i in range(4):
    modelo = input("Nome do carro: ")
    preco = float(input("Preço do carro: "))
    soma += preco

    if maiorPreco is None or preco > maiorPreco:
        maiorPreco = preco
        maiorModelo = modelo
    if menorPreco is None or preco < menorPreco:
        menorPreco = preco
        menorModelo = modelo

print(f"A soma de todos os carros é de R$ {soma}")
print(f"O modelo {maiorModelo} é o mais caro com valor de R$ {maiorPreco}")
print(f"O modelo {menorModelo} é o mais barato com valor de R$ {menorPreco}")

