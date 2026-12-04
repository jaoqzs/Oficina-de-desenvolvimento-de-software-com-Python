import tkinter as tk


class Pessoa:
    def __init__(self, nome, idade, salario):
        self.nome = nome
        self.idade = idade
        self.salario = salario

    def exibirDados(self):
        return f"Instância Pessoa -> nome: {self.nome}, idade: {self.idade}, salário: R$ {self.salario}"


def salvar():
    n = campoNome.get()
    i = campoIdade.get()
    s = campoSalario.get()
    novaPessoa = Pessoa(n, i, s)
    print(novaPessoa.exibirDados())


# CRIAÇÃO DA JANELA
janela = tk.Tk()
janela.title("Cadastrar Pessoa:")
janela.geometry("300x300")

tk.Label(janela, text="Nome da pessoa:").pack(pady=(10, 0))
campoNome = tk.Entry(janela)
campoNome.pack()

tk.Label(janela, text="Idade da pessoa:").pack(pady=(10, 0))
campoIdade = tk.Entry(janela)
campoIdade.pack()

tk.Label(janela, text="Salário da pessoa:").pack(pady=(10, 0))
campoSalario = tk.Entry(janela)
campoSalario.pack()

tk.Button(janela, text="Salvar", command=salvar).pack(pady=(20, 0))

janela.mainloop()
