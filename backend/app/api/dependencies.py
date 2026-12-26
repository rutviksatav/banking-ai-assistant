from collections.abc import Generator
from typing import Annotated

from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.app.core.config import settings
from backend.app.core.database import SessionLocal


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


def get_current_customer_id() -> int:
    """Temporary customer identity for local development."""

    if settings.environment != "development":
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Authentication is not configured",
        )

    return settings.demo_customer_id


DatabaseSession = Annotated[Session, Depends(get_db)]
CurrentCustomerId = Annotated[int, Depends(get_current_customer_id)]
