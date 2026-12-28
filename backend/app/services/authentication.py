from sqlalchemy.orm import Session

from backend.app.core.security import hash_password, verify_password
from backend.app.core.tokens import create_access_token
from backend.app.repositories.user import UserRepository
from backend.app.schemas.auth import TokenResponse

DUMMY_PASSWORD_HASH = hash_password("unused-dummy-password")


class AuthenticationService:
    def __init__(self, session: Session):
        self.user_repository = UserRepository(session)

    def authenticate(self, email: str, password: str) -> TokenResponse | None:
        user = self.user_repository.get_by_email(email)

        password_hash = user.password_hash if user else DUMMY_PASSWORD_HASH

        valid_password = verify_password(password, password_hash)

        if user is None or not valid_password or not user.is_active:
            return None

        return TokenResponse(access_token=create_access_token(user.id))
