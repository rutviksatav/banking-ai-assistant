from datetime import UTC, datetime, timedelta

import jwt
import pytest

from backend.app.core.config import settings
from backend.app.core.tokens import (
    create_access_token,
    decode_access_token,
)


@pytest.fixture(autouse=True)
def configure_jwt(monkeypatch):
    monkeypatch.setattr(settings, "jwt_secret_key", "a" * 64)
    monkeypatch.setattr(settings, "access_token_expire_minutes", 15)


def test_create_and_decode_token():
    token = create_access_token(1)
    payload = decode_access_token(token)

    assert payload["sub"] == "1"
    assert payload["token_type"] == "access"
    assert payload["iss"] == settings.jwt_issuer
    assert payload["aud"] == settings.jwt_audience


def test_expired_token():
    payload = decode_access_token(create_access_token(1))
    payload["exp"] = datetime.now(UTC) - timedelta(minutes=1)

    token = jwt.encode(
        payload,
        settings.jwt_secret_key,
        algorithm="HS256",
    )

    with pytest.raises(jwt.ExpiredSignatureError):
        decode_access_token(token)


def test_invalid_signature():
    payload = decode_access_token(create_access_token(1))

    token = jwt.encode(
        payload,
        "b" * 64,
        algorithm="HS256",
    )

    with pytest.raises(jwt.InvalidSignatureError):
        decode_access_token(token)


def test_invalid_audience():
    payload = decode_access_token(create_access_token(1))
    payload["aud"] = "another-api"

    token = jwt.encode(
        payload,
        settings.jwt_secret_key,
        algorithm="HS256",
    )

    with pytest.raises(jwt.InvalidAudienceError):
        decode_access_token(token)


def test_invalid_token_type():
    payload = decode_access_token(create_access_token(1))
    payload["token_type"] = "refresh"

    token = jwt.encode(
        payload,
        settings.jwt_secret_key,
        algorithm="HS256",
    )

    with pytest.raises(jwt.InvalidTokenError):
        decode_access_token(token)


def test_weak_signing_key(monkeypatch):
    monkeypatch.setattr(settings, "jwt_secret_key", "weak")

    with pytest.raises(RuntimeError):
        create_access_token(1)
