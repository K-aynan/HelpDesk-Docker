from sqlalchemy import Column, DateTime, Integer, String, Text, func

from app.database import Base


class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String(120), nullable=False)
    description = Column(Text, nullable=False)
    requester = Column(String(100), nullable=False)

    category = Column(String(30), nullable=False, default="hardware")
    assigned_to = Column(String(100), nullable=False, default="Não atribuído")

    priority = Column(String(20), nullable=False, default="media")
    status = Column(String(30), nullable=False, default="aberto")

    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )