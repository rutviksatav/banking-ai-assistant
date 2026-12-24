from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.app.models import Customer


class CustomerRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_by_id(self, customer_id: int) -> Customer | None:
        return self.session.get(Customer, customer_id)

    def get_by_email(self, email: str) -> Customer | None:
        stmt = select(Customer).where(Customer.email == email)

        return self.session.scalar(stmt)
