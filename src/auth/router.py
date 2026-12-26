from fastapi import APIRouter, Depends

from src.auth.schemas import LoginRequest, TokenResponse
from src.auth.service import AuthService
from src.auth.service_impl import AuthServiceImpl
from src.auth.exceptions import InvalidCredentialsException


router = APIRouter(prefix="/auth", tags=["Authentication"])


def get_auth_service() -> AuthService:
    return AuthServiceImpl()


@router.post("/login", response_model=TokenResponse)
def login(
    data: LoginRequest,
    service: AuthService = Depends(get_auth_service)
):
    return service.login(data)
