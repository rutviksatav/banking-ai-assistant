from datetime import datetime

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    ForeignKey,
    String,
    func,
    true,
)
from sqlalchemy.orm import Mapped, mapped_column

from backend.app.core.database import Base


class User(Base):
    __tablename__ = "users"

    __table_args__ = (
        CheckConstraint(
            "role IN ('customer', 'support', 'admin')",
            name="ck_user_role",
        ),
        CheckConstraint(
            "role != 'customer' OR customer_id IS NOT NULL",
            name="ck_user_customer_identity",
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    customer_id: Mapped[int | None] = mapped_column(
        ForeignKey("customers.id"),
        unique=True,
        nullable=True,
    )

    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)

    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)

    role: Mapped[str] = mapped_column(String(20), nullable=False, default="customer")

    is_active: Mapped[bool] = mapped_column(
        Boolean, nullable=False, server_default=true()
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
    )
