from unittest.mock import MagicMock

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from backend.app.api.dependencies import get_db
from backend.app.core.config import settings
from backend.app.core.security import hash_password
from backend.app.core.tokens import decode_access_token
from backend.app.main import app
from backend.app.models.user import User


@pytest.fixture
def session():
    return MagicMock(spec=Session)


@pytest.fixture
def client(session, monkeypatch):
    monkeypatch.setattr(settings, "jwt_secret_key", "a" * 64)
    app.dependency_overrides[get_db] = lambda: session

    try:
        yield TestClient(app)
    finally:
        app.dependency_overrides.clear()


@pytest.fixture
def user():
    return User(
        id=1,
        email="rahul@example.com",
        password_hash=hash_password("TestPassword123"),
        role="customer",
        customer_id=1,
        is_active=True,
    )


def test_successful_login(client, session, user):
    session.scalar.return_value = user

    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": user.email,
            "password": "TestPassword123",
        },
    )

    assert response.status_code == 200

    data = response.json()
    assert data["token_type"] == "bearer"
    assert decode_access_token(data["access_token"])["sub"] == "1"
    assert response.headers["cache-control"] == "no-store"


def test_invalid_password(client, session, user):
    session.scalar.return_value = user

    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": user.email,
            "password": "WrongPassword",
        },
    )

    assert response.status_code == 401


def test_unknown_user(client, session):
    session.scalar.return_value = None

    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "unknown@example.com",
            "password": "TestPassword123",
        },
    )

    assert response.status_code == 401


def test_inactive_user(client, session, user):
    user.is_active = False
    session.scalar.return_value = user

    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": user.email,
            "password": "TestPassword123",
        },
    )

    assert response.status_code == 401


def test_missing_password(client):
    response = client.post(
        "/api/v1/auth/login",
        json={"email": "rahul@example.com"},
    )

    assert response.status_code == 422
