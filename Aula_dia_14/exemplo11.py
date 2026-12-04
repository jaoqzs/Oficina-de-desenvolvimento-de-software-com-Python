# Condicional simples
# Crie um algoritmo para controlar a entrada de pessoas em uma festa. Entre com o nome e a idade
# Se pessoa for >= que idade, pode entrar

nome = input("Digite o seu nome: ")
idade = int(input("Digite a idade: "))

if idade >= 18:
    print(f"{nome} está liberado!")
else:
    print(f"{nome} é menor de idade. Não está liberado :(")
