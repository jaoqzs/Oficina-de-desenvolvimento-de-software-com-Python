def somar(a, b):
    return a+b

def sub (a, b):
    return a-b

def multi (a, b):
    return a*b

def divi (a, b):
    return a/b

x = int(input("Digite um número: "))
y = int(input("Digite outro número: "))

print(f"A soma: {somar (x, y)}")
print(f"A subtração: {sub (x, y)}")
print(f"A multiplicação: {multi (x, y)}")
print(f"A divisão: {divi (x, y)}")
