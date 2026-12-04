import math

a = b = c = delta = 0

x1 = x2 = raiz = 0.0

a= int(input("Digite o valor para A: "))
b= int(input("Digite o valor para B: "))
c= int(input("Digite o valor para C: "))

delta = b**2 - 4*a*c

print(f"Delta é: {delta}")

if delta < 0:
    print(f"O delta é negativo, não gera valor real")
else:
    raiz = math.sqrt(delta)
    x1 = (-b + raiz)/(2*a)
    x2 = (-b - raiz)/(2*a)

    print(f"O x' é igual a {x1}\nO x'' é igual a {x2}")
