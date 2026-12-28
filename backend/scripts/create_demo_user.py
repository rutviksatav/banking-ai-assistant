from getpass import getpass

from sqlalchemy import select

from backend.app.core.config import settings
from backend.app.core.database import SessionLocal
from backend.app.core.security import hash_password
from backend.app.models.customer import Customer
from backend.app.models.user import User
from backend.app.repositories.user import UserRepository


def main() -> None:
    if settings.environment != "development":
        raise RuntimeError("Only allowed in development")

    email = "rahul@example.com"

    with SessionLocal() as session:
        repository = UserRepository(session)

        if repository.get_by_email(email):
            print("Demo user already exists")
            return

        customer = session.scalar(select(Customer).where(Customer.email == email))

        if customer is None:
            print("Demo customer not found")
            return

        password = getpass("Enter demo password: ")
        confirmation = getpass("Confirm demo password: ")

        if password != confirmation:
            print("Passwords do not match")
            return

        if not 12 <= len(password) <= 128:
            print("Password must contain 12 to 128 characters")
            return

        user = User(
            customer_id=customer.id,
            email=email,
            password_hash=hash_password(password),
            role="customer",
            is_active=True,
        )

        session.add(user)
        session.commit()

        print("Demo user created successfully")


if __name__ == "__main__":
    main()
