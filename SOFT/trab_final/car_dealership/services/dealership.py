from datetime import datetime
from typing import Optional
from models.car import Car, CarStatus
from models.transaction import Transaction, TransactionType
from services.auth import AuthService


class CarDealership:
    def __init__(self, auth_service: AuthService):
        self._auth = auth_service
        self._cars: dict[int, Car] = {}
        self._transactions: dict[int, Transaction] = {}
        self._next_car_id = 1
        self._next_transaction_id = 1

    
    def add_car(self, brand: str, model: str, year: int, price: float) -> Car:
        self._auth.require_admin()
        car = Car(self._next_car_id, brand, model, year, price)
        self._cars[car.id] = car
        self._next_car_id += 1
        return car

    def update_car(self, car_id: int, brand: str = None, model: str = None,
                   year: int = None, price: float = None) -> Car:
        self._auth.require_admin()
        car = self._cars.get(car_id)
        if not car:
            raise ValueError("Carro não encontrado")

        if brand:
            car.brand = brand
        if model:
            car.model = model
        if year:
            car.year = year
        if price:
            car.price = price
        return car

    def remove_car(self, car_id: int) -> None:
        self._auth.require_admin()
        if car_id not in self._cars:
            raise ValueError("Carro não encontrado")
        del self._cars[car_id]

    
    def sell_car_to_dealership(self, brand: str, model: str, year: int, price: float) -> Transaction:
        user = self._auth.require_authenticated()
        amount = price * 1.15
        car = Car(self._next_car_id, brand, model, year, amount)
        self._cars[car.id] = car
        self._next_car_id += 1

        transaction = Transaction(
            self._next_transaction_id,
            car.id,
            user.id,
            TransactionType.SALE,
            price,
            amount,
            datetime.now()
        )
        self._transactions[transaction.id] = transaction
        self._next_transaction_id += 1
        return transaction

    def buy_car(self, car_id: int) -> Transaction:
        user = self._auth.require_authenticated()
        car = self._cars.get(car_id)
        if not car or car.status != CarStatus.AVAILABLE:
            raise ValueError("Carro indisponível")

        car.status = CarStatus.SOLD
        transaction = Transaction(
            self._next_transaction_id,
            car_id,
            user.id,
            TransactionType.SALE,
            car.price * 0.85,
            car.price,
            datetime.now()
        )
        self._transactions[transaction.id] = transaction
        self._next_transaction_id += 1
        return transaction

    def rent_car(self, car_id: int, days: int) -> Transaction:
        user = self._auth.require_authenticated()
        car = self._cars.get(car_id)
        if not car or car.status != CarStatus.AVAILABLE:
            raise ValueError("Carro indisponível")

        car.status = CarStatus.RENTED
        daily_rate = car.price * 0.01
        transaction = Transaction(
            self._next_transaction_id,
            car_id,
            user.id,
            TransactionType.RENTAL,
            car.price,
            daily_rate * days,
            datetime.now()
        )
        self._transactions[transaction.id] = transaction
        self._next_transaction_id += 1
        return transaction

    def return_car(self, car_id: int) -> None:
        self._auth.require_authenticated()
        car = self._cars.get(car_id)
        if not car or car.status != CarStatus.RENTED:
            raise ValueError("Carro não está alugado")
        car.status = CarStatus.AVAILABLE

    
    def list_available_cars(self) -> list[Car]:
        return [car for car in self._cars.values() if car.status == CarStatus.AVAILABLE]

    def get_transactions(self) -> list[Transaction]:
        
        user = self._auth.require_authenticated()

        
        
        return [t for t in self._transactions.values() if t.user_id == user.id]
    
    
    def get_user_rentals(self) -> list[Car]:
        """Retorna uma lista de carros que estão atualmente alugados pelo usuário logado."""
        user = self._auth.require_authenticated()
        user_rentals = []
        
        for car in self._cars.values():
            
            if car.status == CarStatus.RENTED:
                
                car_trans = [t for t in self._transactions.values() if t.car_id == car.id]
                
                if car_trans:
                    
                    last_trans = max(car_trans, key=lambda t: t.id)
                    
                    
                    if (last_trans.user_id == user.id and 
                        last_trans.type == TransactionType.RENTAL):
                        user_rentals.append(car)
                        
        return user_rentals
