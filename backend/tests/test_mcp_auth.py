import asyncio

import pytest

from backend.app.core.config import settings
from backend.app.core.tokens import create_access_token
from backend.app.mcp_servers.auth import JWTTokenVerifier


@pytest.fixture(autouse=True)
def configure_jwt(monkeypatch):
    monkeypatch.setattr(settings, "jwt_secret_key", "a" * 64)


def test_valid_token():
    verifier = JWTTokenVerifier()
    token = create_access_token(1)

    result = asyncio.run(verifier.verify_token(token))

    assert result is not None
    assert result.client_id == "1"
    assert result.subject == "1"


def test_invalid_token():
    verifier = JWTTokenVerifier()

    result = asyncio.run(verifier.verify_token("invalid-token"))

    assert result is None


def test_invalid_user_id():
    verifier = JWTTokenVerifier()
    token = create_access_token(0)

    result = asyncio.run(verifier.verify_token(token))

    assert result is None
