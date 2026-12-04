aluno = ""
x = "sair"
status = ""
n1 = n2 = media = somaGeral = 0.0
cont = 0

while aluno != x:
    aluno = input("Digite o nome do aluno ou sair para fechar o sistema: ")
    if aluno == x:
        break
    else:
        n1 = float(input("Digite a primeira nota: "))
        n2 = float(input("Digite a segunda nota: "))
        media = (n1 + n2) / 2
        if media >= 5:
            status = "Aprovado"
            print(f"O aluno {aluno} está {status} com média {media}")
        else:
            status = "Reprovado"
            print(f"O aluno {aluno} está {status} com média {media}")

        cont=cont+1
        somaGeral += media
        
print(f"\nMedia geral: {somaGeral/cont}")
print(f"\nTotal de alunos: {cont}")
        

