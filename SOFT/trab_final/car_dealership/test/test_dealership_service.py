import unittest
from services.auth import AuthService
from services.dealership import CarDealership
from models.user import UserRole
from models.car import CarStatus


class TestCarDealership(unittest.TestCase):

    def setUp(self):
        """Configura um ambiente limpo para cada teste."""
        self.auth = AuthService()
        self.dealership = CarDealership(self.auth)

        self.admin = self.auth.register(
            "Admin", "admin@a.com", "pass", UserRole.ADMIN)
        self.client = self.auth.register(
            "Cliente", "client@c.com", "pass", UserRole.CLIENT)

        self.auth.login("admin@a.com", "pass")
        self.car1_available = self.dealership.add_car("VW", "Gol", 2020, 50000)
        self.car2_available = self.dealership.add_car(
            "Fiat", "Uno", 2018, 30000)
        self.auth.logout()

    def test_buy_car_success(self):
        """
        Testa o 'caminho feliz' de uma compra:
        1. Cliente loga.
        2. Carro é comprado.
        3. Status do carro muda para SOLD.
        4. Uma transação é criada.
        """
        self.auth.login("client@c.com", "pass")

        car_id = self.car1_available.id
        transaction = self.dealership.buy_car(car_id)

        self.assertEqual(self.car1_available.status, CarStatus.SOLD)

        self.assertEqual(transaction.car_id, 10)
        self.assertEqual(transaction.user_id, self.client.id)
        self.assertEqual(transaction.amount, 50000)
        self.assertEqual(len(self.dealership.get_transactions()), 1)

    def test_buy_car_fails_if_sold(self):
        """
        Testa a integridade dos dados: não se pode comprar um carro
        que já foi vendido.
        """

        self.auth.login("client@c.com", "pass")
        self.dealership.buy_car(self.car1_available.id)
        self.auth.logout()

        client2 = self.auth.register(
            "Cliente 2", "c2@c.com", "pass", UserRole.CLIENT)
        self.auth.login("c2@c.com", "pass")

        with self.assertRaises(ValueError, msg="Carro indisponível"):
            self.dealership.buy_car(self.car1_available.id)

    def test_buy_car_fails_if_not_authenticated(self):
        """Testa a segurança: não se pode comprar um carro sem estar logado."""

        self.auth.logout()
        with self.assertRaises(PermissionError, msg="Usuário não autenticado"):
            self.dealership.buy_car(self.car1_available.id)

    def test_add_car_fails_for_client(self):
        """Testa o RBAC: um cliente não pode adicionar um carro."""
        self.auth.login("client@c.com", "pass")

        with self.assertRaises(PermissionError, msg="Acesso negado: apenas administradores"):
            self.dealership.add_car("Tesla", "Model 3", 2023, 200000)

    def test_return_car_success(self):
        """
        Testa se a devolução de um carro alugado altera seu
        status de RENTED para AVAILABLE.
        """
        self.auth.login("client@c.com", "pass")

        car_id = self.car2_available.id
        self.dealership.rent_car(car_id, days=5)
        self.assertEqual(self.car2_available.status, CarStatus.RENTED)

        self.dealership.return_car(car_id)
        self.assertEqual(self.car2_available.status, CarStatus.AVAILABLE)

    def test_return_car_fails_if_not_rented(self):
        """Testa a lógica: não se pode devolver um carro que não está alugado."""
        self.auth.login("client@c.com", "pass")

        with self.assertRaises(ValueError, msg="Carro não está alugado"):
            self.dealership.return_car(self.car1_available.id)


if __name__ == '__main__':
    unittest.main()
