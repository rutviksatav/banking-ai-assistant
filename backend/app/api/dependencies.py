from collections.abc import Generator
from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from backend.app.core.database import SessionLocal


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


def get_current_customer_id() -> int:
    # Temporary identity for local POC development.
    return 1


DatabaseSession = Annotated[Session, Depends(get_db)]

CurrentCustomerId = Annotated[int, Depends(get_current_customer_id)]
