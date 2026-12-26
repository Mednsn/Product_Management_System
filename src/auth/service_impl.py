
from src.core.config import settings
from src.auth.service import AuthService
from src.auth.schemas import LoginRequest, TokenResponse
from src.auth.security import verify_password, create_access_token
from src.auth.exceptions import InvalidCredentialsException

class AuthServiceImpl(AuthService):

    def login(self, data: LoginRequest) -> TokenResponse:

        if data.username != settings.ADMIN_USERNAME:
            raise InvalidCredentialsException("Invalid username or password")
        password_is_valid = verify_password(
            data.password,
            settings.ADMIN_PASSWORD_HASH
        )

        if not password_is_valid:
            raise InvalidCredentialsException("Invalid username or password")
        access_token = create_access_token(data.username)

        return TokenResponse(
            access_token=access_token,
            token_type="bearer"
        )
