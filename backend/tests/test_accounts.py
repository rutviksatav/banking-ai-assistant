from datetime import UTC, datetime
from decimal import Decimal
from unittest.mock import MagicMock

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import Session

from backend.app.api.dependencies import (
    get_current_customer_id,
    get_db,
)
from backend.app.main import create_app
from backend.app.models import Account, Transaction


@pytest.fixture
def mock_db():
    return MagicMock(spec=Session)


@pytest.fixture
def client(mock_db):
    app = create_app()

    app.dependency_overrides[get_db] = lambda: mock_db

    app.dependency_overrides[get_current_customer_id] = lambda: 1

    with TestClient(
        app,
        raise_server_exceptions=False,
    ) as test_client:
        yield test_client

    app.dependency_overrides.clear()


@pytest.fixture
def sample_account():
    return Account(
        id=1,
        customer_id=1,
        account_number="ACC10001",
        account_type="savings",
        balance=Decimal("54000.00"),
    )


@pytest.fixture
def sample_transaction():
    return Transaction(
        id=1,
        account_id=1,
        amount=Decimal("60000.00"),
        transaction_type="credit",
        description="Salary",
        created_at=datetime(2026, 12, 24, tzinfo=UTC),
    )


def test_get_accounts(
    client,
    mock_db,
    sample_account,
):
    mock_db.scalars.return_value.all.return_value = [sample_account]

    response = client.get("/api/v1/accounts")

    assert response.status_code == 200

    assert response.json() == [
        {
            "account_number": "ACC10001",
            "account_type": "savings",
            "balance": "54000.00",
        }
    ]


def test_get_accounts_empty(client, mock_db):
    mock_db.scalars.return_value.all.return_value = []

    response = client.get("/api/v1/accounts")

    assert response.status_code == 200
    assert response.json() == []


def test_get_account_balance(
    client,
    mock_db,
    sample_account,
):
    mock_db.scalar.return_value = sample_account

    response = client.get("/api/v1/accounts/ACC10001/balance")

    assert response.status_code == 200

    assert response.json() == {
        "account_number": "ACC10001",
        "balance": "54000.00",
    }


def test_get_account_balance_not_found(
    client,
    mock_db,
):
    mock_db.scalar.return_value = None

    response = client.get("/api/v1/accounts/ACC99999/balance")

    assert response.status_code == 404

    assert response.json() == {
        "detail": "Account not found",
    }


def test_get_other_customer_balance(
    client,
    mock_db,
):
    mock_db.scalar.return_value = None

    response = client.get("/api/v1/accounts/ACC10003/balance")

    assert response.status_code == 404


def test_get_transactions(
    client,
    mock_db,
    sample_account,
    sample_transaction,
):
    mock_db.scalar.return_value = sample_account

    mock_db.scalars.return_value.all.return_value = [sample_transaction]

    response = client.get("/api/v1/accounts/ACC10001/transactions")

    assert response.status_code == 200

    transactions = response.json()

    assert len(transactions) == 1
    assert transactions[0]["amount"] == "60000.00"
    assert transactions[0]["transaction_type"] == "credit"
    assert transactions[0]["description"] == "Salary"


@pytest.mark.parametrize(
    "query",
    [
        "limit=0",
        "limit=101",
        "limit=abc",
        "offset=-1",
    ],
)
def test_invalid_pagination(client, mock_db, query):
    response = client.get(f"/api/v1/accounts/ACC10001/transactions?{query}")

    assert response.status_code == 422

    mock_db.scalar.assert_not_called()
    mock_db.scalars.assert_not_called()


def test_transactions_account_not_found(
    client,
    mock_db,
):
    mock_db.scalar.return_value = None

    response = client.get("/api/v1/accounts/ACC10003/transactions")

    assert response.status_code == 404

    mock_db.scalars.assert_not_called()


def test_database_unavailable(client, mock_db):
    mock_db.scalars.side_effect = OperationalError(
        "SELECT accounts",
        {},
        Exception("Connection refused"),
    )

    response = client.get("/api/v1/accounts")

    assert response.status_code == 503

    assert response.json() == {
        "detail": "Database temporarily unavailable",
    }


def test_unexpected_error(client, mock_db):
    mock_db.scalars.side_effect = RuntimeError("Internal sensitive information")

    response = client.get("/api/v1/accounts")

    assert response.status_code == 500

    assert response.json() == {
        "detail": "Internal server error",
    }

    assert "Internal sensitive information" not in response.text
