
from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Optional


class TransactionType(Enum):
    SALE = "venda"
    PURCHASE = "compra"
    RENTAL = "aluguel"


@dataclass
class Transaction:
    id: int
    car_id: int
    user_id: int
    type: TransactionType
    buy_price: float
    amount: float
    date: datetime
    return_date: Optional[datetime] = None