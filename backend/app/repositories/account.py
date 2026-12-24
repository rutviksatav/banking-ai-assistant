from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.app.models import Account


class AccountRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_by_customer_id(self, customer_id: int) -> list[Account]:

        stmt = select(Account).where(Account.customer_id == customer_id)

        return list(self.session.scalars(stmt).all())

    def get_by_account_number(
        self, customer_id: int, account_number: str
    ) -> Account | None:

        stmt = select(Account).where(
            Account.customer_id == customer_id,
            Account.account_number == account_number,
        )

        return self.session.scalar(stmt)
