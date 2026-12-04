def exibir_menu ():
    print("\n---SISTEMA DE CADASTRO---")
    print("\n1---CADASTRAR---")
    print("\n2---LISTAR---")
    print("\n3---BUSCAR POR NOME---")
    print("\n4---ALTERAR---")
    print("\n5---EXCLUIR---")
    print("\n0---SAIR---\n")

def cadastrar(vetor):
    print("\n---NOVO CADASTRO---")
    nome = input("Digite o nome: ").strip()
    idade = int(input("Digite a idade: "))
    salario = float(input("Digite o salário: "))

    pessoa = {
        "nome": nome,
        "idade": idade,
        "salario": salario
    }

    vetor.append(pessoa)
    print(f"{nome} cadastrada com sucesso")

def listar(vetor):
    print("\n---LISTA DE DADOS---")
    if not vetor:
        print("\nNenhuma pessoa adicionada")
        return

    for i, pessoa in enumerate(vetor):
        print(f"ID: {i}, nome: {pessoa['nome']}, a idade: {pessoa['idade']}")

def pesquisar(vetor):
    print("\n---PESQUISAR DADOS---")
    busca = input("Digite o nome para busca: ")
    achei = False

    for i, pessoa in enumerate(vetor):
        if busca  in pessoa["nome"]:
            print(f"ID: {i}, nome: {pessoa['nome']}, a idade: {pessoa['idade']}")
            achei = True
    if not achei:
        print("\nNenhuma pessoa encontrada")

def main():
    cadastros = []

    while True:
        exibir_menu()
        op = input("Escolha uma opção: ")
        if op == "1":
            cadastrar(cadastros)
        elif op == "2":
            listar(cadastros)
        elif op == "3":
            pesquisar(cadastros)
        elif op == "0":
            print("Sair do programa!")
            break
        else:
            print("Opção invalida!")

if __name__ == "__main__":
    main()
