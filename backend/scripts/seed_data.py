from decimal import Decimal

from sqlalchemy import select

from backend.app.core.database import SessionLocal
from backend.app.models import Account, Customer, Transaction


def seed_data():
    with SessionLocal() as session:
        existing = session.scalar(select(Customer.id).limit(1))

        if existing is not None:
            print("Database already contains customers.")
            return

        customers = [
            Customer(
                full_name="Rahul Sharma",
                email="rahul@example.com",
            ),
            Customer(
                full_name="Priya Patel",
                email="priya@example.com",
            ),
            Customer(
                full_name="Amit Shah",
                email="amit@example.com",
            ),
        ]

        session.add_all(customers)
        session.flush()

        accounts = [
            Account(
                customer_id=customers[0].id,
                account_number="ACC10001",
                account_type="savings",
                balance=Decimal("54000.00"),
            ),
            Account(
                customer_id=customers[0].id,
                account_number="ACC10002",
                account_type="current",
                balance=Decimal("120000.00"),
            ),
            Account(
                customer_id=customers[1].id,
                account_number="ACC10003",
                account_type="savings",
                balance=Decimal("35000.00"),
            ),
            Account(
                customer_id=customers[2].id,
                account_number="ACC10004",
                account_type="savings",
                balance=Decimal("82000.00"),
            ),
        ]

        session.add_all(accounts)
        session.flush()

        transaction_data = [
            (0, "60000", "credit", "Salary"),
            (0, "6000", "debit", "Shopping"),
            (1, "150000", "credit", "Business payment"),
            (1, "30000", "debit", "Office expenses"),
            (2, "40000", "credit", "Salary"),
            (2, "5000", "debit", "Rent"),
            (3, "90000", "credit", "Salary"),
            (3, "8000", "debit", "Travel"),
        ]

        transactions = [
            Transaction(
                account_id=accounts[index].id,
                amount=Decimal(amount),
                transaction_type=txn_type,
                description=description,
            )
            for index, amount, txn_type, description in transaction_data
        ]

        session.add_all(transactions)
        session.commit()

        print("Database seeded successfully.")


if __name__ == "__main__":
    seed_data()
