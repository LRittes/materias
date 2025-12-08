class UsuarioView:
    def __init__(self, controller, model):
        self.controller = controller
        self.model = model
        self.model.add_view(self)

    def update(self):
        self.mostrar_usuarios()
        print("-------------------------------------------------")

    def mostrar_usuarios(self):
        usuarios = self.model.get_usuarios()
        print("\n=== Lista de Usuários Cadastrados ===")
        if not usuarios:
            print("Nenhum usuário cadastrado.")
        else:
            for usuario in usuarios:
                print(f"- {usuario}")
        print("====================================")

    def add_novo_usuario(self):
        nome = input("Digite o nome do novo usuário: ")
        self.controller.add_usuario(nome)

    def run(self):
        print("Aplicação de Usuários MVC iniciada.")
        self.mostrar_usuarios()
        
        while True:
            print("\nOpções:")
            print("1. Adicionar novo usuário")
            print("2. Sair")
            escolha = input("Escolha uma opção: ")

            if escolha == '1':
                self.add_novo_usuario()
            elif escolha == '2':
                print("Saindo...")
                break
            else:
                print("Opção inválida. Tente novamente.")
