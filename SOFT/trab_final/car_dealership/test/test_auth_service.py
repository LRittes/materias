import unittest
from services.auth import AuthService
from models.user import UserRole

class TestAuthService(unittest.TestCase):

    def setUp(self):
        self.auth = AuthService()
        self.admin_user = self.auth.register(
            "Admin", "admin@loja.com", "admin123", UserRole.ADMIN
        )
        self.client_user = self.auth.register(
            "Cliente", "cliente@email.com", "cliente123", UserRole.CLIENT
        )
        self.auth.logout()

    def test_login_success(self):
        """
        Testa se um login válido com credenciais corretas funciona
        e define o _current_user.
        """
        user = self.auth.login("admin@loja.com", "admin123")
        self.assertEqual(user, self.admin_user)
        self.assertEqual(self.auth.get_current_user(), self.admin_user)

    def test_login_fails_wrong_password(self):
        """Testa se o login falha (levanta ValueError) com senha errada."""
        with self.assertRaises(ValueError, msg="Credenciais inválidas"):
            self.auth.login("admin@loja.com", "senhaerrada")
        self.assertIsNone(self.auth.get_current_user())

    def test_login_fails_wrong_email(self):
        """Testa se o login falha (levanta ValueError) com email inexistente."""
        with self.assertRaises(ValueError, msg="Credenciais inválidas"):
            self.auth.login("errado@loja.com", "admin123")
        self.assertIsNone(self.auth.get_current_user())

    def test_require_admin_success(self):
        """
        Testa se 'require_admin' permite a passagem quando um admin está logado.
        """
        self.auth.login("admin@loja.com", "admin123")
        try:
            self.auth.require_admin()
        except PermissionError:
            self.fail("require_admin() levantou PermissionError inesperadamente")

    def test_require_admin_fails_for_client(self):
        """
        Testa se 'require_admin' bloqueia (levanta PermissionError) quando um cliente está logado.
        """
        self.auth.login("cliente@email.com", "cliente123")
        with self.assertRaises(PermissionError, msg="Acesso negado: apenas administradores"):
            self.auth.require_admin()

    def test_require_admin_fails_if_not_logged_in(self):
        """
        Testa se 'require_admin' bloqueia (levanta PermissionError)
        quando ninguém está logado.
        """
        with self.assertRaises(PermissionError, msg="Usuário não autenticado"):
            self.auth.require_admin()

    def test_require_authenticated_fails_if_not_logged_in(self):
        """
        Testa se 'require_authenticated' bloqueia (levanta PermissionError)
        quando ninguém está logado.
        """
        with self.assertRaises(PermissionError, msg="Usuário não autenticado"):
            self.auth.require_authenticated()

if __name__ == '__main__':
    unittest.main()