from typing import Optional
from models.user import User, UserRole


class AuthService:
    def __init__(self):
        self._users: dict[int, User] = {}
        self._next_user_id = 1
        self._current_user: Optional[User] = None

    def register(self, name: str, email: str, password: str, role: UserRole) -> User:
        user = User(self._next_user_id, name, email, password, role)
        self._users[user.id] = user
        self._next_user_id += 1
        return user

    def login(self, email: str, password: str) -> User:
        user = next((u for u in self._users.values() if u.email == email), None)
        if not user or user.password != password:
            raise ValueError("Credenciais inválidas")
        self._current_user = user
        return user

    def logout(self) -> None:
        self._current_user = None

    def get_current_user(self) -> Optional[User]:
        return self._current_user

    def require_admin(self) -> None:
        if not self._current_user or self._current_user.role != UserRole.ADMIN:
            raise PermissionError("Acesso negado: apenas administradores")

    def require_client(self) -> None:
        if not self._current_user or self._current_user.role != UserRole.CLIENT:
            raise PermissionError("Acesso negado: apenas clientes")

    def require_authenticated(self) -> User:
        if not self._current_user:
            raise PermissionError("Usuário não autenticado")
        return self._current_user