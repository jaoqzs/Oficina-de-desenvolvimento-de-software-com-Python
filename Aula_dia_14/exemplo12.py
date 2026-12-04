nome = input("Digite seu nome: ")
n1 = float(input("Digite sua primeira nota: "))
n2 = float(input("Digite sua segunda nota: "))
n3 = float(input("Digite sua terceira nota: "))
media = (n1 + n2 + n3) /3

if media >= 6.0:
    print(f"O aluno {nome} tem média {media:.2f} e está aprovado(a)!")
else:
    print(f"O aluno {nome} tem média {media:.2f} e está reprovado(a)!")
         
