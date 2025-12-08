
from dataclasses import dataclass
from enum import Enum


class CarStatus(Enum):
    AVAILABLE = "disponível"
    SOLD = "vendido"
    RENTED = "alugado"

@dataclass
class Car:
    id: int
    brand: str
    model: str
    year: int
    price: float
    status: CarStatus = CarStatus.AVAILABLE