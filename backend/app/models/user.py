from datetime import datetime;
from sqlalchemy import DateTime, String, func, true
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base

class User(Base) : 
    __tablename__ = "user"

    id : Mapped[int] = mapped_column(primary_key = True)

    name : Mapped[str] = mapped_column(
        String(200),
        nullable = False,
    )

    gmail : Mapped[str] = mapped_column(
        String(200),
        nullable = False,
        unique = True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )
    
    is_active : Mapped[bool] = mapped_column(
        nullable = False,
        server_default=true(),
    )

    hash_password : Mapped[str] = mapped_column(
        String(200),
        nullable = False,
    )

