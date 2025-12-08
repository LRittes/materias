class Livro:
    def __init__(self, titulo, autor, genero, quantidade_disponivel=0, quantidade_comprada=0):
        self.titulo = titulo
        self.autor = autor
        self.genero = genero
        self.quantidade_disponivel = quantidade_disponivel
        self.quantidade_comprada = quantidade_comprada

    def __str__(self):
        return f"{self.titulo} - {self.autor} ({self.genero})"

class Sistema:
    def __init__(self):
        self.lista_livros_total = []

class UsuarioAdministrador:
    @staticmethod
    def inserir_novo_livro(sistema, titulo, autor, genero, quantidade_disponivel):
        for livro_existente in sistema.lista_livros_total:
            if livro_existente.titulo == titulo:
                print("Livro com mesmo título já existe. Não é possível adicionar.")
                return

        try:
            quantidade_disponivel = int(quantidade_disponivel)
        except ValueError:
            print("A quantidade deve ser um número inteiro.")
            return

        livro = Livro(titulo, autor, genero, quantidade_disponivel)
        sistema.lista_livros_total.append(livro)
        print(f"Novo livro inserido: {livro}")

    @staticmethod
    def visualizar_estoque(sistema):
        print("Estoque:")
        for livro in sistema.lista_livros_total:
            print(f"{livro} - Quantidade Disponível: {livro.quantidade_disponivel}")

    @staticmethod
    def aumentar_quantidade_estoque(sistema, titulo, quantidade):
        try:
            quantidade = int(quantidade)
        except ValueError:
            print("A quantidade deve ser um número inteiro.")
            return
        
        for livro in sistema.lista_livros_total:
            if livro.titulo == titulo:
                livro.quantidade_disponivel += quantidade
                print(f"Quantidade de {livro.titulo} aumentada para {livro.quantidade_disponivel}")
                return
        print("Livro não encontrado.")


class UsuarioCliente:
    @staticmethod
    def comprar_livro(sistema, titulo):
        for livro in sistema.lista_livros_total:
            if livro.titulo == titulo:
                if livro.quantidade_disponivel > 0:
                    livro.quantidade_comprada += 1
                    livro.quantidade_disponivel -= 1
                    print(f"{livro.titulo} comprado com sucesso!")
                else:
                    print(f"{livro.titulo} está indisponível.")
                return
        print("Livro não encontrado.")

    @staticmethod
    def listar_livros_comprados(sistema):
        print("Livros comprados:")
        for livro in sistema.lista_livros_total:
            if livro.quantidade_comprada > 0:
                print(f"{livro.titulo} - Quantidade Comprada: {livro.quantidade_comprada}")

    @staticmethod
    def ver_dados_livro(sistema, titulo):
        for livro in sistema.lista_livros_total:
            if livro.titulo == titulo:
                print(f"Dados de {livro.titulo}:")
                print(f" - Gênero: {livro.genero}")
                print(f" - Autor: {livro.autor}")
                return
        print("Livro não encontrado.")

    @staticmethod
    def visualizar_estoque(sistema):
        UsuarioAdministrador.visualizar_estoque(sistema)

def main():
    sistema = Sistema()

    while True:
        print("\nMenu Principal:")
        print("1. Entrar como Administrador")
        print("2. Entrar como Cliente")
        print("3. Sair")

        escolha = input("Escolha uma opção: ")

        if escolha == "1":
            menu_adm(sistema)
        elif escolha == "2":
            menu_cliente(sistema)
        elif escolha == "3":
            print("Saindo do programa. Até mais!")
            break
        else:
            print("Opção inválida. Tente novamente.")

def menu_adm(sistema):
    while True:
        print("\nMenu Administrador:")
        print("1. Inserir novo livro")
        print("2. Visualizar estoque")
        print("3. Aumentar quantidade de livro no estoque")
        print("4. Voltar para o Menu Principal")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            titulo = input("Digite o título do livro: ")
            autor = input("Digite o autor do livro: ")
            genero = input("Digite o gênero do livro: ")
            quantidade_disponivel = input("Digite a quantidade disponível: ")
            UsuarioAdministrador.inserir_novo_livro(sistema, titulo, autor, genero, quantidade_disponivel)
        elif opcao == "2":
            UsuarioAdministrador.visualizar_estoque(sistema)
        elif opcao == "3":
            titulo = input("Digite o título do livro: ")
            quantidade = input("Digite a quantidade a ser adicionada: ")
            UsuarioAdministrador.aumentar_quantidade_estoque(sistema, titulo, quantidade)
        elif opcao == "4":
            break
        else:
            print("Opção inválida. Tente novamente.")

def menu_cliente(sistema):
    while True:
        print("\nMenu Cliente:")
        print("1. Comprar livro")
        print("2. Listar livros comprados")
        print("3. Ver dados de um livro")
        print("4. Visualizar estoque")
        print("5. Voltar para o Menu Principal")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            titulo = input("Digite o título do livro que deseja comprar: ")
            UsuarioCliente.comprar_livro(sistema, titulo)
        elif opcao == "2":
            UsuarioCliente.listar_livros_comprados(sistema)
        elif opcao == "3":
            titulo = input("Digite o título do livro que deseja ver os dados: ")
            UsuarioCliente.ver_dados_livro(sistema, titulo)
        elif opcao == "4":
            UsuarioCliente.visualizar_estoque(sistema)
        elif opcao == "5":
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()