class UsuarioController:
    def __init__(self, model):
        self.model = model

    def add_usuario(self, nome):
        self.model.add_usuario(nome)