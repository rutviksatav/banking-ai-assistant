from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.app.models import Account, Transaction


class TransactionRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_by_account_id(
        self,
        customer_id: int,
        account_id: int,
        limit: int = 10,
        offset: int = 0,
    ) -> list[Transaction]:

        stmt = (
            select(Transaction)
            .join(Account, Transaction.account_id == Account.id)
            .where(
                Account.customer_id == customer_id,
                Transaction.account_id == account_id,
            )
            .order_by(
                Transaction.created_at.desc(),
                Transaction.id.desc(),
            )
            .limit(limit)
            .offset(offset)
        )

        return list(self.session.scalars(stmt).all())
