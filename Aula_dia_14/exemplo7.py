#Crie um algortimo para entrar com o nome, a nota 1, 2 e 3 de aluno e calcular uma média

somaMedia = 0.0
nome = input("Digite o seu nome: ")
n1 = float(input("Digite sua primeiro nota: "))
n2 = float(input("Digite sua segunda nota: "))
n3 = float(input("Digite sua terceira nota: "))

somaMedia = (n1 + n2 + n3) / 3

print(f"A média do aluno {nome} foi: {somaMedia}")
