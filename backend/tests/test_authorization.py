from unittest.mock import MagicMock

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from backend.app.api.dependencies import get_db
from backend.app.core.config import settings
from backend.app.core.tokens import create_access_token
from backend.app.main import app
from backend.app.models.user import User


@pytest.fixture
def session():
    return MagicMock(spec=Session)


@pytest.fixture
def client(session, monkeypatch):
    monkeypatch.setattr(settings, "jwt_secret_key", "test-secret-key-" * 4)

    app.dependency_overrides[get_db] = lambda: session

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.pop(get_db, None)


@pytest.fixture
def user():
    return User(
        id=1,
        customer_id=1,
        email="rahul@example.com",
        role="customer",
        is_active=True,
    )


@pytest.fixture
def headers():
    token = create_access_token(1)
    return {"Authorization": f"Bearer {token}"}


def test_missing_token(client):
    response = client.get("/api/v1/accounts")

    assert response.status_code == 401


def test_invalid_token(client):
    response = client.get(
        "/api/v1/accounts",
        headers={"Authorization": "Bearer invalid-token"},
    )

    assert response.status_code == 401


def test_expired_token(client, monkeypatch):
    monkeypatch.setattr(settings, "access_token_expire_minutes", -1)

    token = create_access_token(1)

    response = client.get(
        "/api/v1/accounts",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 401


def test_unknown_user(client, session, headers):
    session.get.return_value = None

    response = client.get("/api/v1/accounts", headers=headers)

    assert response.status_code == 401


def test_inactive_user(client, session, user, headers):
    user.is_active = False
    session.get.return_value = user

    response = client.get("/api/v1/accounts", headers=headers)

    assert response.status_code == 401


def test_admin_cannot_access_customer_endpoint(client, session, user, headers):
    user.role = "admin"
    user.customer_id = None
    session.get.return_value = user

    response = client.get("/api/v1/accounts", headers=headers)

    assert response.status_code == 403


def test_authenticated_customer(client, session, user, headers):
    session.get.return_value = user
    session.scalars.return_value.all.return_value = []

    response = client.get("/api/v1/accounts", headers=headers)

    assert response.status_code == 200
    assert response.json() == []
    session.get.assert_called_once_with(User, 1)


def test_other_customer_account(client, session, user, headers):
    session.get.return_value = user
    session.scalar.return_value = None

    response = client.get(
        "/api/v1/accounts/ACC10003/balance",
        headers=headers,
    )

    assert response.status_code == 404
