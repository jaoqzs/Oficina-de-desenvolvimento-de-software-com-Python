#Crie um algortimo que receba o nome do aluno
#As duas notas, calcule a média e adicione o status
#Aprovado, em exame e reprovado

nome = input("Digite o seu nome: ")
n1 = float(input("Digite a primeira nota: "))
n2 = float(input("Digite a segunda nota: "))
media = (n1 + n2) /2

if media >= 6:
    print(f"O aluno estã aprovado com média: {media}")
elif media >=4 and media <6:
    print(f"O aluno está em exame final com média: {media}")
else:
    print(f"Aluno está reprovado com média: {media}")
