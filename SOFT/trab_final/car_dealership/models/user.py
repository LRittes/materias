
from dataclasses import dataclass
from enum import Enum


class UserRole(Enum):
    ADMIN = "admin"
    CLIENT = "client"


@dataclass
class User:
    id: int
    name: str
    email: str
    password: str
    role: UserRole