# Digite o nome e sobrenome. a idade e salãrio de uma pessoa e calcule o INSS que é de 11% e mostre o desconto e o novo salário
nome = input("Digite o primeiro nome: ")
sobrenome = input("Digite o sobrenome: ")
idade = int(input("Digite sua idade: "))
salario = float(input("Qual é o seu salário? "))

inss = salario - (salario*0.11) #salario*11/100
desconto = salario - inss

print(f"\nBem-vindo(a) {nome} {sobrenome} ({idade}), seu salãrio informado foi de R${salario}\n---\nSeu desconto de INSS foi R${desconto}(11%) e seu novo salário com o desconto é R${inss}")
