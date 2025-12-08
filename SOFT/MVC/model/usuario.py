class UsuarioModel:
    def __init__(self):
        self._usuarios = []
        self._views = [] 

    def add_view(self, view):
        self._views.append(view)

    def notify_views(self):
        for view in self._views:
            view.update() 

    def add_usuario(self, nome):
        if nome and nome not in self._usuarios:
            self._usuarios.append(nome)
            print(f"(Model: Usuário '{nome}' adicionado. Notificando views...)")
            self.notify_views()
        else:
            print(f"(Model: Usuário '{nome}' já existe ou nome inválido. Nenhuma ação tomada.)")

    def get_usuarios(self):
        return self._usuarios
