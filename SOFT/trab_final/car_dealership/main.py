import time
from services.auth import AuthService
from services.dealership import CarDealership
from models.user import UserRole
from models.transaction import TransactionType

class OperacaoCancelada(Exception):
    pass

class CLI:
    def __init__(self):
        self.auth = AuthService()
        self.dealership = CarDealership(self.auth)
        self._setup_initial_data()

    def _setup_initial_data(self):
        self.auth.register("Admin", "admin@email.com", "123", UserRole.ADMIN)
        self.auth.register("Cliente", "cli@email.com", "123", UserRole.CLIENT)
        self.auth.register("cli2", "cli2@email.com", "123", UserRole.CLIENT)

    def clear_screen(self):
        print("\n" * 50)

    

    def _executar(self, funcao, *args):
        """Método mágico que roda qualquer função e trata o 'Voltar'"""
        try:
            funcao(*args)
        except OperacaoCancelada:
            print("\n>> Operação cancelada. Voltando ao menu...")
            time.sleep(1)

    def _checar_cancelamento(self, valor):
        if valor.strip() == '0':
            raise OperacaoCancelada()

    def _ler_string(self, mensagem: str, obrigatorio: bool = True) -> str:
        while True:
            
            valor = input(f"{mensagem} (0 para voltar): ").strip()
            
            
            self._checar_cancelamento(valor)
            
            if not valor and obrigatorio:
                print(">> Erro: Este campo não pode ficar vazio.")
                continue
            return valor

    def _ler_int(self, mensagem: str, obrigatorio: bool = True) -> int | None:
        while True:
            valor = input(f"{mensagem} (0 para voltar): ").strip()
            self._checar_cancelamento(valor)
            
            if not valor:
                if not obrigatorio:
                    return None
                print(">> Erro: Este campo é obrigatório.")
                continue
            try:
                return int(valor)
            except ValueError:
                print(">> Erro: Digite um número inteiro válido.")

    def _ler_float(self, mensagem: str, obrigatorio: bool = True) -> float | None:
        while True:
            valor = input(f"{mensagem} (0 para voltar): ").strip().replace(',', '.')
            self._checar_cancelamento(valor)
            
            if not valor:
                if not obrigatorio:
                    return None
                print(">> Erro: Este campo é obrigatório.")
                continue
            try:
                return float(valor)
            except ValueError:
                print(">> Erro: Digite um valor numérico válido.")

    def show_menu_guest(self):
        print("\n=== SISTEMA DE CONCESSIONÁRIA ===")
        print("1. Login")
        print("2. Registrar")
        print("0. Sair")
        return input("Escolha: ").strip()

    def show_menu_admin(self):
        print("\n=== MENU ADMINISTRADOR ===")
        print("1. Adicionar carro")
        print("2. Atualizar carro")
        print("3. Remover carro")
        print("4. Listar carros")
        print("5. Ver transações")
        print("0. Logout")
        return input("Escolha: ").strip()

    def show_menu_client(self):
        print("\n=== MENU CLIENTE ===")
        print("1. Comprar carro")
        print("2. Vender carro")
        print("3. Alugar carro")
        print("4. Devolver carro alugado")
        print("5. Listar carros disponíveis")
        print("6. Ver minhas transações")
        print("0. Logout")
        return input("Escolha: ").strip()

    def handle_login(self):
        email = self._ler_string("Email: ")
        password = self._ler_string("Senha: ")
        try:
            user = self.auth.login(email, password)
            print(f"\nBem-vindo, {user.name}!")
            input("Pressione Enter...")
        except ValueError as e:
            print(f"\nErro: {e}")
            input("Pressione Enter...")

    def handle_register(self):
        name = self._ler_string("Nome: ")
        email = self._ler_string("Email: ")
        password = self._ler_string("Senha: ")
        
        print("1. Administrador")
        print("2. Cliente")
        
        while True:
            role_choice = input("Tipo de usuário: ").strip()
            if role_choice in ["1", "2"]:
                break
            print(">> Opção inválida. Digite 1 ou 2.")

        role = UserRole.ADMIN if role_choice == "1" else UserRole.CLIENT
        
        try:
            self.auth.register(name, email, password, role)
            print("\nUsuário registrado com sucesso!")
        except Exception as e:
            print(f"\nErro ao registrar: {e}")
        input("Pressione Enter...")

    def handle_add_car(self):
        
        brand = self._ler_string("Marca: ")
        model = self._ler_string("Modelo: ")
        year = self._ler_int("Ano: ")
        price = self._ler_float("Preço: ")
        
        try:
            car = self.dealership.add_car(brand, model, year, price)
            print(f"\nCarro adicionado: {car.id} - {car.brand} {car.model}")
            input("Pressione Enter...")
        except (ValueError, PermissionError) as e:
            print(f"\nErro: {e}")
            input("Pressione Enter...")

    def handle_update_car(self):
        self.list_all_cars()
        car_id = self._ler_int("\nID do carro para atualizar: ")
        
        print("(Deixe em branco para manter o valor atual)")
        brand = self._ler_string("Nova marca: ", obrigatorio=False)
        model = self._ler_string("Novo modelo: ", obrigatorio=False)
        year = self._ler_int("Novo ano: ", obrigatorio=False)
        price = self._ler_float("Novo preço: ", obrigatorio=False)
        
        try:
            car = self.dealership.update_car(car_id, brand, model, year, price)
            print(f"\nCarro atualizado: {car.brand} {car.model}")
            input("Pressione Enter...")
        except (ValueError, PermissionError) as e:
            print(f"\nErro: {e}")
            input("Pressione Enter...")

    def handle_remove_car(self):
        self.list_all_cars()
        car_id = self._ler_int("\nID do carro a remover: ")
        
        try:
            self.dealership.remove_car(car_id)
            print("\nCarro removido com sucesso!")
            input("Pressione Enter...")
        except (ValueError, PermissionError) as e:
            print(f"\nErro: {e}")
            input("Pressione Enter...")

    def list_all_cars(self):
        print("\n=== TODOS OS CARROS ===")
        if not self.dealership._cars:
            print("Nenhum carro cadastrado.")
            return

        for car in self.dealership._cars.values():
            print(f"{car.id}: {car.brand} {car.model} ({car.year}) - R$ {car.price:.2f} - {car.status.value}")

    def list_available_cars(self):
        print("\n=== CARROS DISPONÍVEIS ===")
        cars = self.dealership.list_available_cars()
        if not cars:
            print("Nenhum carro disponível")
        for car in cars:
            print(f"{car.id}: {car.brand} {car.model} ({car.year}) - R$ {car.price:.2f}")

    def handle_buy_car(self):
        if len(self.dealership.list_available_cars()) == 0:
            print("\nNenhum carro disponível para compra.")
            time.sleep(2)
            return

        self.list_available_cars()
        car_id = self._ler_int("\nID do carro: ")
        
        try:
            transaction = self.dealership.buy_car(car_id)
            print(f"\nCompra realizada! Valor: R$ {transaction.amount:.2f}")
            input("Pressione Enter...")
        except (ValueError, PermissionError) as e:
            print(f"\nErro: {e}")
            input("Pressione Enter...")

    def handle_sell_car(self):
        brand = self._ler_string("Marca: ")
        model = self._ler_string("Modelo: ")
        year = self._ler_int("Ano: ")
        price = self._ler_float("Preço desejado: ")
        
        try:
            transaction = self.dealership.sell_car_to_dealership(brand, model, year, price)
            print(f"\nVenda realizada! Valor recebido: R$ {transaction.buy_price:.2f}")
            input("Pressione Enter...")
        except (ValueError, PermissionError) as e:
            print(f"\nErro: {e}")
            input("Pressione Enter...")

    def handle_rent_car(self):
        if len(self.dealership.list_available_cars()) == 0:
            print("\nNenhum carro disponível para aluguel.")
            time.sleep(2)
            return
        
        self.list_available_cars()
        car_id = self._ler_int("\nID do carro: ")
        days = self._ler_int("Quantidade de dias: ")
        
        try:
            transaction = self.dealership.rent_car(car_id, days)
            print(f"\nAluguel realizado! Valor: R$ {transaction.amount:.2f}")
            input("Pressione Enter...")
        except (ValueError, PermissionError) as e:
            print(f"\nErro: {e}")
            input("Pressione Enter...")

    def handle_return_car(self):
        try:
            
            rentals = self.dealership.get_user_rentals()
            
            if not rentals:
                print("\n>> Você não possui carros alugados no momento.")
                time.sleep(2)
                return

            
            print("\n=== SEUS CARROS ALUGADOS ===")
            for car in rentals:
                print(f"ID {car.id}: {car.brand} {car.model} ({car.year})")

            
            car_id = self._ler_int("\nID do carro a devolver: ")
            
            
            
            
            
            self.dealership.return_car(car_id)
            print("\nCarro devolvido com sucesso!")
            input("Pressione Enter...")
            
        except (ValueError, PermissionError) as e:
            print(f"\nErro: {e}")
            input("Pressione Enter...")

    def show_transactions(self):
        try:
            print("\n=== TRANSAÇÕES ===")
            transactions = self.dealership.get_transactions()
            if not transactions:
                print("Nenhuma transação encontrada")
            
            for t in transactions:
                amount = t.amount
                if t.type == TransactionType.SALE:
                    amount = t.buy_price
                
                print(f"ID: {t.id} | Tipo: {t.type.value.capitalize()} | "
                      f"Carro ID: {t.car_id} | Valor: R$ {amount:.2f} | "
                      f"Data: {t.date.strftime('%d/%m/%Y %H:%M')}")
            
            input("\nPressione Enter...")
        except PermissionError as e:
            print(f"\nErro: {e}")
            input("Pressione Enter...")

    def run(self):
        while True:
            self.clear_screen()
            user = self.auth.get_current_user()
            
            if not user:
                choice = self.show_menu_guest()
                if choice == "1":
                    self._executar(self.handle_login) 
                elif choice == "2":
                    self._executar(self.handle_register) 
                elif choice == "0":
                    print("\nSaindo...")
                    break
            
            elif user.role == UserRole.ADMIN:
                choice = self.show_menu_admin()
                if choice == "1":
                    self._executar(self.handle_add_car) 
                elif choice == "2":
                    self._executar(self.handle_update_car)
                elif choice == "3":
                    self._executar(self.handle_remove_car)
                elif choice == "4":
                    self.list_all_cars()
                    input("\nPressione Enter...")
                elif choice == "5":
                    self.show_transactions()
                elif choice == "0":
                    self.auth.logout()
                    print("\nLogout realizado!")
                    time.sleep(1)

            elif user.role == UserRole.CLIENT:
                choice = self.show_menu_client()
                if choice == "1":
                    self._executar(self.handle_buy_car)
                elif choice == "2":
                    self._executar(self.handle_sell_car)
                elif choice == "3":
                    self._executar(self.handle_rent_car)
                elif choice == "4":
                    self._executar(self.handle_return_car)
                elif choice == "5":
                    self.list_available_cars()
                    input("\nPressione Enter...")
                elif choice == "6":
                    self.show_transactions()
                elif choice == "0":
                    self.auth.logout()
                    print("\nLogout realizado!")
                    time.sleep(1)

if __name__ == "__main__":
    cli = CLI()
    cli.run()