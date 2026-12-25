from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class AccountResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    account_number: str
    account_type: str
    balance: Decimal


class AccountBalanceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    account_number: str
    balance: Decimal
