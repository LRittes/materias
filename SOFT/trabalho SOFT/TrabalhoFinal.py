class Livro:
    def __init__(self, titulo, autor, genero):
        self.titulo = titulo
        self.autor = autor
        self.genero = genero

    def __str__(self):
        return f"{self.titulo} - {self.autor} ({self.genero})"


class Cliente:
    def __init__(self, nome, cpf):
        self.nome = nome
        self.cpf = cpf
        self.livros_comprados = []

    def comprar_livro(self, livro):
        self.livros_comprados.append(livro)
        print(f"{self.nome} comprou o livro: {livro}")

    def listar_livros_comprados(self):
        print(f"{self.nome} comprou os seguintes livros:")
        for livro in self.livros_comprados:
            print(f" - {livro}")


class Administrador:
    def __init__(self):
        self.lista_livros = []
        self.lista_clientes = []

    def inserir_livro(self, livro):
        self.lista_livros.append(livro)
        print(f"Livro inserido na livraria: {livro}")

    def listar_livros(self):
        print("Lista de livros na livraria:")
        for livro in self.lista_livros:
            print(f" - {livro}")


class Principal:
    def __init__(self):
        self.admin = Administrador()

    def exibir_menu(self):
        print("\nEscolha uma opção:")
        print("1. Cadastrar Cliente")
        print("2. Adicionar Livro na Livraria")
        print("3. Comprar Livro")
        print("4. Listar Livros na Livraria")
        print("5. Sair")

    def main(self):
        while True:
            self.exibir_menu()
            opcao = input("Digite o número da opção desejada: ")

            if opcao == "1":
                nome = input("Digite o nome do cliente: ")
                cpf = input("Digite o CPF do cliente: ")
                cliente_encontrado = None
                for cliente in self.admin.lista_clientes:
                    if cliente.nome == nome and cliente.cpf == cpf:
                        cliente_encontrado = cliente
                        break
                if not cliente_encontrado:
                    cliente_encontrado = Cliente(nome, cpf)
                    self.admin.lista_clientes.append(cliente_encontrado)
                    print(f"Cliente {nome} cadastrado com sucesso!")
                else:
                    print("Cliente já cadastrado.")
            elif opcao == "2":
                titulo = input("Digite o título do livro: ")
                autor = input("Digite o autor do livro: ")
                genero = input("Digite o gênero do livro: ")
                livro = Livro(titulo, autor, genero)
                self.admin.inserir_livro(livro)
            elif opcao == "3":
                cliente_nome = input("Digite o nome do cliente: ")
                cliente_cpf = input("Digite o CPF do cliente: ")
                livro_titulo = input("Digite o título do livro desejado: ")
                self.comprar_livro(cliente_nome, cliente_cpf, livro_titulo)
            elif opcao == "4":
                self.admin.listar_livros()
            elif opcao == "5":
                print("Saindo do programa. Até mais!")
                break
            elif opcao == "6":  # Adicione a opção para mostrar os livros comprados por um cliente
                cliente_nome = input("Digite o nome do cliente: ")
                cliente_cpf = input("Digite o CPF do cliente: ")
                self.mostrar_livros_comprados(cliente_nome, cliente_cpf)
            else:
                print("Opção inválida. Tente novamente.")

    def comprar_livro(self, cliente_nome, cliente_cpf, livro_titulo):
        # Procurar o cliente na lista de clientes ou cadastrar se não existir
        cliente_encontrado = None
        for cliente in self.admin.lista_clientes:
            if cliente.nome == cliente_nome and cliente.cpf == cliente_cpf:
                cliente_encontrado = cliente
                break
        if not cliente_encontrado:
            cliente_encontrado = Cliente(cliente_nome, cliente_cpf)
            self.admin.lista_clientes.append(cliente_encontrado)
            print(f"Cliente {cliente_nome} cadastrado com sucesso!")

        # Procurar o livro na lista de livros ou informar se não existir
        livro_encontrado = None
        for livro in self.admin.lista_livros:
            if livro.titulo == livro_titulo:
                livro_encontrado = livro
                break
        if not livro_encontrado:
            print("Livro não encontrado. Verifique os dados e tente novamente.")
            return

        # Efetuar a compra
        cliente_encontrado.comprar_livro(livro_encontrado)

    def mostrar_livros_comprados(self, cliente_nome, cliente_cpf):
        for cliente in self.admin.lista_clientes:
            if cliente.nome == cliente_nome and cliente.cpf == cliente_cpf:
                cliente.listar_livros_comprados()
                return
        print("Cliente não encontrado. Verifique os dados e tente novamente.")

# Criando uma instância da classe Principal
app = Principal()

# Executando o programa
app.main()
