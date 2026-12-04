#Crie um program que calcule a média ponderada de duas notas, onde a primeira nota tem peso 2 e a segunda nota de peso 3

somaMedia = 0.0
nome = input("Digite o seu nome: ")
n1 = (float(input("Digite sua primeiro nota: "))*2)
n2 = (float(input("Digite sua segunda nota: "))*3)

somaMedia = (n1 + n2) / 5

print(f"A média do aluno {nome} foi: {somaMedia}")
