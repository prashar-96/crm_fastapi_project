from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.database import Base


class Task(Base):

    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String(100))

    description = Column(String(255))

    status = Column(
        String,
        default="pending"
    )

    lead_id = Column(
        Integer,
        ForeignKey("leads.id")
    )

    assigned_to = Column(
        Integer,
        ForeignKey("user.id")
    )

    lead = relationship(
        "Lead",
        back_populates="tasks"
    )

    user = relationship(
        "User"
    )