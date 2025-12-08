from model.usuario import UsuarioModel
from view.usuarioView import UsuarioView
from controller.usuarioController import UsuarioController

if __name__ == "__main__":
    model = UsuarioModel()

    controller = UsuarioController(model)

    view = UsuarioView(controller, model)

    view.run()
