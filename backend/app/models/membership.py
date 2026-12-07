from datetime import datetime

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    String,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base

class Membership(Base):
    __tablename__ = "memberships"
    __table_args__ = (
        UniqueConstraint(
            "user_id",
            "organization_id",
            name="uq_memberships_user_organization",
        ),
        CheckConstraint(
            "role IN ('owner', 'admin', 'member')",
            name="ck_memberships_role",
        ),
    )

    id : Mapped[int] = mapped_column(primary_key = True)
    user_id : Mapped[int] = mapped_column(
        ForeignKey("user.id",ondelete = "CASCADE"),
        nullable = False
    )

    organization_id : Mapped[int] = mapped_column(
        ForeignKey("organization.id",ondelete = "CASCADE"),
        nullable = False
    )

    role : Mapped[str] = mapped_column(
        String(200),
        nullable = False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
     )

    


