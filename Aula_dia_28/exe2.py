numeros = []

numeros.append(50) #o append adiciona elementos
numeros.append(70)
numeros.append(100)
numeros.append(150)

print("Lista inicial: ", numeros)

busca = int(input("Digite o número para buscar: "))
if busca in numeros:
    indice = numeros.index(busca)
    posicao = indice + 1
    print(f"O numero: {busca} e a posição: {posicao}")

    numeros[indice] = 500  # substitui o número encontrado por 500
    print("Lista alterada: ", numeros)
else:
    print("Número não encontrado")

if 100 in numeros:
    numeros.remove(100)
print("Lista final: ", numeros)
