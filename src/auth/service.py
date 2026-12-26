
from abc import ABC, abstractmethod

from src.auth.schemas import LoginRequest, TokenResponse


class AuthService(ABC):

    @abstractmethod
    def login(self, data: LoginRequest) -> TokenResponse:
        pass
