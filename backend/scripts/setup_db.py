from alembic import command
from alembic.config import Config
from sqlalchemy import text

from backend.app.core.config import settings
from backend.app.core.database import engine
from backend.scripts.seed_data import seed_data


def main() -> None:
    if settings.environment != "development":
        raise RuntimeError("Database setup is only allowed in development mode.")

    print("Banking AI Assistant - Database Setup")
    print("-" * 45)

    print("[1/3] Checking database connection...")

    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    print("Database connection successful.")

    print("\n[2/3] Applying database migrations...")

    alembic_config = Config("alembic.ini")
    command.upgrade(alembic_config, "head")

    print("Database migrations completed.")

    print("\n[3/3] Initializing synthetic banking data...")

    seed_data()

    print("\nDatabase setup completed successfully.")


if __name__ == "__main__":
    main()
