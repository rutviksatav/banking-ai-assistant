from fastapi import APIRouter, HTTPException, Response, status

from backend.app.api.dependencies import DatabaseSession
from backend.app.schemas.auth import LoginRequest, TokenResponse
from backend.app.services.authentication import AuthenticationService

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login", response_model=TokenResponse)
def login(
    request: LoginRequest,
    response: Response,
    session: DatabaseSession,
) -> TokenResponse:
    service = AuthenticationService(session)

    tokens = service.authenticate(
        email=request.email.strip().lower(),
        password=request.password.get_secret_value(),
    )

    if tokens is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    response.headers["Cache-Control"] = "no-store"
    response.headers["Pragma"] = "no-cache"

    return tokens
