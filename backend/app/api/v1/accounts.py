from typing import Annotated

from fastapi import APIRouter, HTTPException, Query, status

from backend.app.api.dependencies import (
    CurrentCustomerId,
    DatabaseSession,
)
from backend.app.repositories.account import AccountRepository
from backend.app.repositories.transaction import TransactionRepository
from backend.app.schemas.account import (
    AccountBalanceResponse,
    AccountResponse,
)
from backend.app.schemas.transaction import TransactionResponse

router = APIRouter(
    prefix="/accounts",
    tags=["Accounts"],
)


@router.get("", response_model=list[AccountResponse])
def get_accounts(
    db: DatabaseSession,
    customer_id: CurrentCustomerId,
):
    repository = AccountRepository(db)

    return repository.get_by_customer_id(customer_id)


@router.get(
    "/{account_number}/balance",
    response_model=AccountBalanceResponse,
)
def get_account_balance(
    account_number: str,
    db: DatabaseSession,
    customer_id: CurrentCustomerId,
):
    repository = AccountRepository(db)

    account = repository.get_by_account_number(
        customer_id=customer_id,
        account_number=account_number,
    )

    if account is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Account not found",
        )

    return account


@router.get(
    "/{account_number}/transactions",
    response_model=list[TransactionResponse],
)
def get_account_transactions(
    account_number: str,
    db: DatabaseSession,
    customer_id: CurrentCustomerId,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
    offset: Annotated[int, Query(ge=0)] = 0,
):
    account_repository = AccountRepository(db)

    account = account_repository.get_by_account_number(
        customer_id=customer_id,
        account_number=account_number,
    )

    if account is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Account not found",
        )

    transaction_repository = TransactionRepository(db)

    return transaction_repository.get_by_account_id(
        customer_id=customer_id,
        account_id=account.id,
        limit=limit,
        offset=offset,
    )
