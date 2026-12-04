#Crie um algortimo para contar quantos produtos foram informados
#Ate o usuario digitar sair

x = "sair"
produto = ""
cont = 0

while produto != x:
    produto = input("Digite um produto ou digite sair para fechar o programa: ")
    if produto == x:
        break
    else:
        print(f"{produto} cadastrado com sucesso")
        cont = cont + 1

print(f"Total de produtos cadastrado: {cont}")
