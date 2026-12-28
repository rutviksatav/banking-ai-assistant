from datetime import UTC, datetime, timedelta
from uuid import uuid4

import jwt

from backend.app.core.config import settings

ALGORITHM = "HS256"


def get_signing_key() -> str:
    if len(settings.jwt_secret_key.encode()) < 32:
        raise RuntimeError("JWT secret must be at least 32 bytes")

    return settings.jwt_secret_key


def create_access_token(user_id: int) -> str:
    now = datetime.now(UTC)

    payload = {
        "sub": str(user_id),
        "iss": settings.jwt_issuer,
        "aud": settings.jwt_audience,
        "iat": now,
        "exp": now + timedelta(minutes=settings.access_token_expire_minutes),
        "jti": str(uuid4()),
        "token_type": "access",
    }

    return jwt.encode(
        payload,
        get_signing_key(),
        algorithm=ALGORITHM,
    )


def decode_access_token(token: str) -> dict:
    payload = jwt.decode(
        token,
        get_signing_key(),
        algorithms=[ALGORITHM],
        issuer=settings.jwt_issuer,
        audience=settings.jwt_audience,
        options={
            "require": [
                "sub",
                "iss",
                "aud",
                "iat",
                "exp",
                "jti",
                "token_type",
            ]
        },
    )

    if payload["token_type"] != "access":
        raise jwt.InvalidTokenError("Invalid token type")

    return payload
